# GoodNews · Recepciones: hoja de control de calidad

Hoja «Recepción» del control de calidad con fotos de incidencias, y qué recepciones ve cada usuario.

> **Maqueta de migración.** Generado automáticamente con `tools/maqueta_generar.py` a partir de Odoo producción (solo lectura). Copia exacta de lo hecho con Studio, con los mismos nombres técnicos.

## Cuándo se instala

Solo en una base **sin** este desarrollo (nueva o migrada). En las bases actuales de GoodNews (test y producción) ya existe con Studio y la instalación fallaría por nombres duplicados.

Depende de: `base_automation`, `gn_recepcion_calidad_base`, `gn_studio_grupos`, `quality`, `quality_control`, `stock`.

## Qué contiene

**Automatizaciones** (2)

- Alerta recepciones con diferencia (quality.check, on_create_or_write)
- Attach reception picture for quality checks (x_quality_check_worksheet_template_1, on_create_or_write)

**Acciones de servidor** (2)

- Ejecutar código (x_quality_check_worksheet_template_1)
- Ejecutar código (quality.check)

**Acciones de ventana** (1)

- Worksheets (x_quality_check_worksheet_template_1)

**Vistas** (4)

- template_view_Recepción (x_quality_check_worksheet_template_1)
- tree_view_Recepción (x_quality_check_worksheet_template_1)
- search_view_Recepción (x_quality_check_worksheet_template_1)
- Odoo Studio: template_view_Recepción customization (x_quality_check_worksheet_template_1)

**Reglas de registro** (3)

- Recepciones solo del almacén asignado al usuario
- x_quality_check_worksheet_template_1_own
- x_quality_check_worksheet_template_1_all

## Hoja de control de calidad

Este modelo es una **hoja de control de calidad** («Recepción»). En Odoo la crea la plantilla de hojas (Calidad → Configuración → Plantillas de hojas). Aquí se crea como modelo normal con sus vistas; en la base nueva hay que crear la plantilla «Recepción» y enlazarla a este modelo, y asignarla al punto de control QCP00001.

<!-- a mano: tools/maqueta_generar.py conserva desde aquí hasta el final al regenerar -->
## «Validar y aprobar calidad» (desde el 02/12/2026, versión 17.0.1.1.0)

Botón en las recepciones para que algunas personas validen **sin pasar la hoja de control**: un clic aprueba los controles pendientes (lo mismo que entrar en el control y pulsar «Aprobar») y valida la recepción. La hoja «Recepción» queda vacía a propósito. En el chatter de la recepción queda una nota interna: «Control de calidad aprobado automáticamente al validar, por <nombre> (N control(es))».

**Quién lo ve:** los usuarios del grupo **«Calidad: aprobación automática al validar»**. Las personas se añaden y se quitan en Odoo (Ajustes › Usuarios y compañías › Grupos), nunca en el módulo. El grupo incluye «Usuario de Calidad», que hace falta para aprobar un control.

**Dónde sale:** solo en recepciones (`incoming`) con algún control **pendiente** (`quality_check_todo`), es decir, en los almacenes con punto de control (QCP00001 España, QCP00002 París, QCP00003 Ámsterdam, QCP00004 Cheapside), y nunca en borrador, hechas ni canceladas. Ahí sustituye al «Validar» y va el primero. Quien no está en el grupo sigue viendo el «Validar» de siempre, que pide la hoja. La Store App de la GN Tools no cambia: allí el control sigue siendo obligatorio.

| Pieza | Fichero | Producción (hecho a mano el 02/12/2026) | Test |
|---|---|---|---|
| Grupo | `security/qc_autoapprove.xml` | `res.groups` 180, xmlid `gn_custom.group_qc_autoapprove` | 194 |
| Acción de servidor (también en ⚙ Acción) | `data/qc_autoapprove_action.xml` | `ir.actions.server` 1918 | 2034 |
| Vista heredada de `stock.view_picking_form` | `views/qc_autoapprove_views.xml` | `ir.ui.view` 6545 | 6697 |

**Por qué está hecho así:**

- Una automatización no puede: al pulsar «Validar», Odoo 17 abre el asistente de calidad antes de que salte cualquier automatización.
- En Odoo 17 una vista heredada no puede llevar `groups_id`, así que el grupo va en el atributo `groups` de cada botón y para eso necesita un identificador externo.
- `quality_check_todo` solo lo pueden usar los usuarios de Calidad. Por eso los Validar originales llevan `groups="!grupo"` y los del grupo tienen su propia copia.

**Al instalar en una base que ya tiene lo hecho a mano** (test o producción de 2026): primero borra la vista 6545 y la acción 1918, o se verían dos botones. El grupo a mano (`gn_custom`) y el del módulo son distintos: pasa los usuarios al del módulo y archiva el otro.

**Para la migración:** depende de `quality_control` (de ahí salen `quality_check_todo` y `check_ids`). Si se regenera la maqueta, `tools/maqueta_generar.py` vuelve a meter estos tres ficheros en el manifest, con su versión y sus dependencias (`HAND`), y conserva esta parte del README.
