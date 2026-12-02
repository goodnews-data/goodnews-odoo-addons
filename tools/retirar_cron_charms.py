"""Hand the charms restriction over from the hand-made cron to gn_charms_pos_stock (GoodNews 2026).

Run it AFTER installing gn_charms_pos_stock. Nothing is deleted; a backup of every touched
record is written first so it can be undone.
  - hand-made scheduled action(s) that call the old server action "Charms: restringir PdV
    según stock" (prod: cron 207 -> action 1915) -> archived (the module one runs)
  - the module scheduled action -> runs as GoodNews Buddy (if that user exists, so the
    chatter notes keep the same author) and starts at the next o'clock hour
The old server action is left as it is: it has no button and nothing calls it any more.

Usage (from the GN Tools repo, it reads the Odoo credentials of its .env):
  python retirar_cron_charms.py <test|prod>                     dry run
  python retirar_cron_charms.py <test|prod> apply               change (writes a backup json)
  python retirar_cron_charms.py <test|prod> undo <backup.json>  put everything back
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.getcwd())
from platform_app.modules.proveedores.config import get_settings  # noqa: E402
from platform_app.modules.proveedores.odoo_client import OdooClient  # noqa: E402

MODULE = "gn_charms_pos_stock"
OLD_NAME = "Charms: restringir PdV según stock"
BUDDY = "GoodNews Buddy"

env, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "dry")
st = get_settings()
c = st.odoo_prod_conn() if env == "prod" else st.odoo_conn()
assert ("test" in c.odoo_url) == (env == "test"), c.odoo_url
cl = OdooClient(c.odoo_url, c.odoo_db, c.odoo_username, c.odoo_password, timeout=300)
X = lambda m, meth, *a, **k: cl.execute_kw(m, meth, list(a), k)  # noqa: E731
print("Entorno:", env, c.odoo_db, "| modo:", mode)

if mode == "undo":
    for row in json.load(open(sys.argv[3], encoding="utf-8")):
        X(row["model"], "write", [row["id"]], row["before"])
        print("restaurado", row["model"], row["id"])
    sys.exit(0)

if not X("ir.module.module", "search_count", [("name", "=", MODULE), ("state", "=", "installed")]):
    raise SystemExit(f"{MODULE} is not installed here: install it first.")
own = {}
for r in X("ir.model.data", "search_read", [("module", "=", MODULE)], fields=["model", "name", "res_id"]):
    own[(r["model"], r["name"])] = r["res_id"]
new_cron = own[("ir.cron", "cron_restrict")]

plan = []
old_actions = [a["id"] for a in X("ir.actions.server", "search_read", [("name", "=", OLD_NAME)], fields=["id"])
               if a["id"] != own[("ir.actions.server", "action_restrict")]]
for cr in X("ir.cron", "search_read", [("active", "=", True), ("id", "!=", new_cron)], fields=["name", "code"]):
    if any(f"browse({a})" in cr["code"] or f"browse([{a}])" in cr["code"] for a in old_actions):
        plan.append(("ir.cron", cr["id"], cr["name"], {"active": True}, {"active": False}))

cur = X("ir.cron", "read", [new_cron], fields=["name", "user_id", "nextcall", "active"])[0]
after = {"active": True}
buddy = X("res.users", "search", [("name", "=", BUDDY)])
if buddy and cur["user_id"][0] != buddy[0]:
    after["user_id"] = buddy[0]
next_hour = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).strftime("%Y-%m-%d %H:00:00")
after["nextcall"] = next_hour
plan.append(("ir.cron", new_cron, cur["name"],
             {"user_id": cur["user_id"][0], "nextcall": cur["nextcall"], "active": cur["active"]}, after))

for model, rid, name, _before, change in plan:
    print(f"  {model} {rid} «{name}» -> {change}")
if mode != "apply":
    print(len(plan), "cambios (no se ha tocado nada; añade 'apply')")
    sys.exit(0)
path = f"retirar_cron_charms_{env}_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"
json.dump([{"model": m, "id": i, "name": n, "before": b} for m, i, n, b, _a in plan],
          open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("copia de seguridad:", os.path.abspath(path))
for model, rid, _n, _b, change in plan:
    X(model, "write", [rid], change)
print(len(plan), "cambios hechos. Para deshacer: undo", path)
