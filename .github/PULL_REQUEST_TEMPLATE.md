## Resumen del cambio

- **Programa afectado:** (01 / 02 / 03 / 04 / 05 / 06 / 07 / transversal)
- **Issue relacionado:** #
- **Descripción breve:**

## Rigor técnico y reproducibilidad

- [ ] Diferencia explícitamente entre datos observados (con fuente y fecha de corte), calibrados y ejercicios sintéticos.
- [ ] Verifica coherencia de unidades y escalas (sin mezclar unidades sintéticas con moneda real sin correspondencia).
- [ ] Incluye pruebas automatizadas y pasa `pytest -q` y `ctest --test-dir build --output-on-failure` (cuando aplique).
- [ ] Documenta límites, supuestos y efectos en la sensibilidad.

## Seguridad y privacidad (obligatorio)

- [ ] Confirmo que el PR **NO** contiene datos personales (PII), expedientes reservados ni bases confidenciales (Ley 1581).
- [ ] Confirmo que el PR **NO** contiene secretos, tokens, llaves API ni archivos `.env`.
- [ ] Entiendo que todo cambio requiere revisión humana y paso completo de CI antes de fusionarse.
