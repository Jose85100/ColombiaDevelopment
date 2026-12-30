# Protocolo de participación abierta y contribución — ColombiaDevelopment

Gracias por participar en **ColombiaDevelopment**, el repositorio técnico abierto de **Colombia Risk** (`https://colombiarisk.com/proyectos`).

Las iniciativas alojadas aquí son **propuestas estructuradas de política pública, arquitectura institucional y desarrollo económico** diseñadas para legisladores, reguladores, banca, gremios, inversionistas, academia y ciudadanía técnica. No son proyectos comerciales en ejecución ni ofertas de captación o inversión.

Este protocolo fija las reglas de **contraste técnico, reproducibilidad y seguridad** que debe cumplir toda contribución.

---

## 1. Cómo participar

### A. Contraste técnico de supuestos, cifras o metodología (Issues)
Si detectas un supuesto débil, una incongruencia de escala/unidades, una fuente oficial más reciente o un riesgo no contemplado:
1. Abre un Issue usando la plantilla **«Contraste técnico de supuestos, cifras o metodología»**.
2. Identifica el programa activo (`01` a `05`), la idea reservada (`06` o `07`) o el recurso transversal, la cifra o regla observada y aporta **evidencia verificable** (DANE, BanRep, SFC, SECOP, SIPSA, IDEAM, normas o literatura técnica).
3. Propón el ajuste concreto y su impacto esperado en el resultado.

### B. Proponer una nueva iniciativa o escenario (Issues)
Si quieres sugerir un nuevo programa o un escenario territorial/sectorial adicional:
1. Abre un Issue usando la plantilla **«Nueva propuesta o escenario»**.
2. Define el problema verificable, los destinatarios públicos o privados, las fuentes de datos públicos disponibles y un criterio falsable de viabilidad.

### C. Aportes de código, modelos o calibraciones (Pull Requests)
Antes de enviar archivos, confirma la titularidad, licencia de los materiales y términos de contribución; consulta la [política propuesta de apertura](docs/OPEN_RELEASE_POLICY.md). Los aportes sin permisos claros no se fusionan. La discusión de propuestas y contraste de evidencia permanecen abiertos.
1. Haz un *fork* del repositorio y crea una rama descriptiva (`fix/...`, `feat/...`, `calibracion/...`).
2. Mantén los cambios acotados a un programa o recurso compartido.
3. Ejecuta las pruebas locales antes de abrir el Pull Request:
   ```bash
   python3 -m pytest -q
   cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build --parallel && ctest --test-dir build --output-on-failure
   ```
4. Completa íntegramente el checklist del `PULL_REQUEST_TEMPLATE.md`.

### D. Mesas técnicas institucionales
Legisladores, entidades públicas, bancos, gremios o universidades que deseen revisar supuestos en una mesa de trabajo pueden escribir a `contacto@colombiarisk.com` (asunto: `Mesa técnica - Propuestas Colombia Risk`).

---

### E. Replicaciones y cooperación financiada
Consulta el [catálogo de referencias públicas](docs/PUBLIC_CATALOG.md) y la [hoja de ruta](docs/COMMUNITY_ROADMAP.md). Vincula la publicación original, define el baseline, la licencia de datos y el criterio de aceptación de la replicación. No confundas una contribución voluntaria con un encargo remunerado; los grants y colaboraciones financiadas requieren condiciones acordadas.

---

## 2. Estándar de rigor y trazabilidad

Toda modificación o propuesta debe cumplir estos cinco criterios:

1. **Separación estricta entre dato observado y modelado:** indica siempre si una cifra es *observada* (con fuente oficial y fecha de corte), *calibrada* o *ejercicio sintético* (con parámetros y semilla explícitos).
2. **Coherencia de escala y unidades:** no mezcles unidades adimensionales/sintéticas con moneda real (COP/USD) sin correspondencia económica verificable.
3. **Reproducibilidad:** los cálculos y gráficos deben poder regenerarse de forma determinística desde el repositorio.
4. **Sensibilidad y límites visibles:** documenta qué variables vuelven inviable el caso y qué riesgos quedan fuera del modelo.
5. **Revisión humana:** ningún cambio se fusiona automáticamente; todos requieren aprobación de mantenedores y paso íntegro de CI.

---

## 3. Reglas obligatorias de seguridad y privacidad

- **Prohibido subir datos personales (PII):** no incluyas nombres no públicos, cédulas, teléfonos, correos personales, bases de clientes ni expedientes judiciales reservados (Ley 1581 de 2012).
- **Prohibido subir información confidencial o propietaria:** no incluyas datos sujetos a reserva bancaria, contractual o empresarial.
- **Prohibido subir secretos o credenciales:** el repositorio ejecuta escaneo automático (`gitleaks`) en cada cambio. No subas llaves API, tokens, contraseñas ni archivos `.env`.
- **Aislamiento de producción:** este repositorio abierto está aislado de la infraestructura de `colombiarisk.com`; ningún Pull Request despliega código en producción.
- **Reportes de seguridad:** consulta [SECURITY.md](SECURITY.md) antes de reportar una vulnerabilidad.

---

## 4. Alcance y límites institucionales

Participar en este repositorio abierto no crea relación contractual, sociedad, mandato, asesoría jurídica o financiera ni compromiso de ejecución por parte de Colombia Risk. Las decisiones legislativas, regulatorias o de inversión corresponden exclusivamente a las entidades y actores habilitados.
