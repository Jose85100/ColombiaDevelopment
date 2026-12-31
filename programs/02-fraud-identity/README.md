# Programa 02 — Fraude, identidad y KYC

Fuente inicial: documento **Fraude** en Drive.

## Cartera inicial
1. Motor de anomalías de originación multimodal.
2. Device/IP/geovelocity risk graph.
3. Detección de identidad sintética mediante grafos.
4. Liveness/deepfake risk orchestration (sin almacenar biometría real en el repo).
5. Behavioral biometrics simulator con datos sintéticos.
6. Network fraud / mule detection con GNN y baselines clásicos.
7. Case-management prioritization y explainability.
8. Adversarial red-team simulator para medir degradación del stack antifraude.

## Arquitectura de defensa
```mermaid
flowchart LR
 A[Solicitud] --> ID[Identidad/KYC]
 A --> DV[Dispositivo/IP]
 A --> BH[Conducta]
 A --> DOC[Documentos]
 ID --> FS[Feature/Signal layer]
 DV --> FS
 BH --> FS
 DOC --> FS
 FS --> R1[Rules]
 FS --> R2[Anomaly ML]
 FS --> R3[Graph risk]
 R1 --> OR[Risk orchestration]
 R2 --> OR
 R3 --> OR
 OR -->|bajo| AP[Auto-aprobación elegible]
 OR -->|medio| ST[Step-up]
 OR -->|alto| CM[Case management]
 CM --> FB[Feedback / labels]
 FB --> FS
```

## Archivos del programa
- `architecture/`: arquitectura del stack antifraude.
- `notebooks/`: contrafactuales por señal y proyección de cartera.
- `python/colombia_dev/`, `cpp/`: modelos y prototipos.
- `tests/`: pruebas del código del programa.

Toda cifra de prevalencia o precisión citada en investigación debe validarse contra fuente primaria antes de usarse como benchmark.

## Cooperación abierta e inteligencia antifraude

Este programa contribuye al desarrollo metodológico de las herramientas antifraude de Colombia Risk. El [Observatorio CIB-001](https://colombiarisk.com/observatorio/ciberataques-patrones-colombia) analiza fraude digital y victimización a nivel territorial y financiero. **ColombiaDevelopment es la capa de contraste técnico abierto**, no el sistema institucional de reportes de ciudadanos ni una base de números denunciados.

- [Laboratorio de cooperación antifraude](examples/cooperation_lab/README.md): explora escenarios ficticios de verificación adicional, revisión humana, evidencia, corrección y caducidad; ejecuta y amplía las pruebas. No hay datos reales, infraestructura operativa ni comunicación con entidades.
- [Proponer una mejora técnica](https://github.com/Jose85100/ColombiaDevelopment/issues/new?template=cooperacion_antifraude.yml): contribuye con hipótesis, modelos, métricas de falsos positivos, pruebas de robustez, criterios de publicación agregada, recomendaciones de prevención o mejoras de accesibilidad.
- Los aportes deben acompañarse de evidencia pública agregada con fuente/licencia o escenarios sintéticos reproducibles. Los cambios se revisan mediante PR, nunca se fusionan automáticamente. Respeta [CONTRIBUTING](../../CONTRIBUTING.md) y [SECURITY](../../SECURITY.md).
- No publiques números celulares, nombres de presuntos responsables o reportantes, capturas reales, mensajes dañinos, enlaces sospechosos, datos de víctimas, claves ni información confidencial. Para reportes reales utiliza canales institucionales de denuncia u orientación; este repositorio no recibe denuncias ni opera mecanismos de bloqueo o decisión financiera.
