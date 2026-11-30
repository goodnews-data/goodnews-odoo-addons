# pos_combo_option_visibility (17.0.2.0.1)

**Qué hace:** en el TPV de Odoo 17, el selector de opciones de un combo respeta la casilla **«Disponible en TPV»** del producto. Odoo estándar solo la aplica a la cuadrícula de productos: un producto desmarcado seguía saliendo como opción de combo.

- Solo JavaScript del TPV (sin código de servidor ni configuración). Filtro visual, no de seguridad.
- Desinstalarlo vuelve al comportamiento estándar.
- **En producción:** instalado (17.0.2.0.1). Autora: Isabella Maffi.
- Guía técnica: [`docs/GUIA_TECNICA.md`](docs/GUIA_TECNICA.md) · historial: [`docs/CHANGELOG.md`](docs/CHANGELOG.md).

Antes vivía en el repo propio `goodnews-data/pos_combo_option_visibility`, que quedó vacío (el push no llegó a subir); desde el 30/11/2026 vive aquí. El zip de la Release es la carpeta del módulo, como la instala Odoo.
