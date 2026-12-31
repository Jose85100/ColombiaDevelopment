# Laboratorio abierto de cooperación antifraude
Prototipo pedagógico independiente de cualquier sistema real. Su finalidad es permitir que personas, universidades y entidades contrasten la lógica de alerta, validación adicional, vigencia y corrección antes de proponer mejoras. No recibe números, casos reales ni datos personales; no consulta servicios ni bloquea operaciones. Los siete escenarios incluidos son ficticios.

## Ejecutar
```sh
cd programs/02-fraud-identity/examples/cooperation_lab
python3 cooperation_lab.py all
python3 cooperation_lab.py corroborated
python3 -m unittest -v test_cooperation_lab
```
El laboratorio devuelve orientaciones de verificación, no una decisión financiera ni identificación de una persona. La suite contrasta siete ejemplos y las 64 combinaciones booleanas de condiciones; no estima eficacia del modelo ni utiliza datos de personas.

## Cooperar
- Proponer mejores reglas de verificación, mecanismos de corrección, pruebas de errores de clasificación y accesibilidad, o análisis con estadísticas públicas agregadas y licencia comprobada.
- Añadir escenarios ficticios, propiedades verificables, casos límite y pruebas antes de proponer un PR. No publicar configuraciones operativas, datos privados, exploit reproducible, mensajes fraudulentos utilizables, nombres ni números. 
- Abrir la plantilla **Programa 02: cooperación antifraude** desde [Issues](https://github.com/Jose85100/ColombiaDevelopment/issues/new/choose), o plantear cambios mediante Pull Request siguiendo [CONTRIBUTING](../../../../CONTRIBUTING.md) y [SECURITY](../../../../SECURITY.md).
- Casos reales: no usar GitHub para reportar, ni incluir números completos/parciales, identidades, capturas o datos de terceros. Consultar [CAI Virtual](https://caivirtual.policia.gov.co/index.php/denuncie) y [orientación de la SFC](https://www.superfinanciera.gov.co/publicaciones/10115896/que-hacer-si-eres-victima/), de acuerdo con el caso. El Observatorio de Colombia Risk y cualquier ejecución institucional forman un ámbito separado; aquí no hay conexión ni acceso.
