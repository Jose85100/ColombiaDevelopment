# Hoja de ruta de cooperación / Collaborative roadmap

ColombiaDevelopment organiza problemas verificables alrededor de programas autónomos. No es un duplicado de Colombia Risk ni un catálogo de productos comerciales. Aquí se puede proponer una idea, contrastar sus supuestos, producir un modelo reproducible, revisar resultados y preparar un piloto sujeto a aprobación.

## Núcleo: cinco programas existentes

| Programa | Evidencia en el repositorio | Próxima tarea de cooperación propuesta |
| --- | --- | --- |
| [01 — Desarrollo territorial y económico](../programs/01-territorial-development/README.md) | Arquitectura, C++/Python, notebooks y pruebas; corredores férreos, logística, energía, conectividad y centros de datos. | Validar parámetros y fuentes territoriales; documentar riesgos físicos, financiación y reproducibilidad. |
| [02 — Fraude, identidad y KYC](../programs/02-fraud-identity/README.md) | Arquitectura, prototipos Python/C++, notebooks y pruebas con señales sintéticas. | Comparar baselines, falsos positivos, robustez y privacidad; nunca usar PII. |
| [03 — Riesgo y analítica judicial](../programs/03-judicial-risk/README.md) | Formulación metodológica en README; no hay motor ni pruebas propios en esta carpeta. | Definir datos legalmente utilizables y construir un baseline sintético con revisión humana. |
| [04 — Agroindustria tecnificada y propiedad campesina](../programs/04-agroindustry-farmer-ownership/README.md) | Arquitectura, tabla departamental, métodos de capital y equidad, notebooks, Python y pruebas. | Contrastar escenarios con datos por cultivo/territorio y medir agua, ingreso neto y derechos de productores. |
| [05 — Integridad pública verificable](../programs/05-public-integrity/README.md) | Diseño R2 y prototipo R3 experimental de integridad: código, demo sintética y pruebas. | Comparar controles independientes, falsos positivos y costes; no confundir el prototipo con blockchain operativa. |

La presencia de código o pruebas no acredita validación externa o piloto. Cada programa usa R0–R5 conforme a [Research → Engineering](RESEARCH_TO_ENGINEERING.md). Para el programa 05 se conserva la clasificación explícita del README; para el resto, dictamen y madurez formal por verificar.

## Ideas previamente identificadas

Las plantillas de contraste ya incluyen dos etiquetas para programas **sin directorio activo**:
- 06 — Capital productivo y propiedad compartida.
- 07 — Sostenibilidad y coexistencia ecológica.

Se conservan sus números. Primero delimitar el problema, revisar conexiones con 01 y 04, y decidir si deben ser programas nuevos o subproyectos; no crear carpetas sin especificación.

## Colaboración con el ecosistema de conocimiento

| Línea candidata (no asignar aún un número de programa) | Evidencia pública | Primer entregable autónomo candidato |
| --- | --- | --- |
| Pagos, interoperabilidad e inclusión | Observatorio: FIN-009/010/011; estudios de coopetición y pagos; laboratorio de pagos | Replicación documentada de indicadores y simulación de adopción con datos autorizados. |
| Datos territoriales, economía y productividad | MAC-001/002, OBS-001/002/007; mercado laboral | Contrato de datos, diccionario, ejemplo geográfico y pruebas de cobertura. |
| Clima, agua y producción sostenible | ESG-SARAS, GEO-001 y agroindustria | Benchmark de exposición con fuentes autorizadas, límites y prueba de sensibilidad. |
| Simulación, ciencia de modelos e IA | Twin, Lab, IFRS 9, contagio regional y perspectivas IA | Baseline sintético autónomo con tarjetas de modelo, comparación y pruebas; no publicar el motor del gemelo. |
| Arquitecturas de datos, privacidad e integridad | Propuestas 02/05 y publicaciones | Especificación de interoperabilidad, demostrador sintético y controles independientes. |
| Educación económica y financiera | Cartillas, herramientas, papers | Ejercicio reproducible, documentación y material con licencias aprobadas. |

El [catálogo de referencias públicas](PUBLIC_CATALOG.md) conserva los enlaces canónicos.

## Participar

1. Consultar programa, datos, hipótesis y limitaciones.
2. Abrir un [issue](https://github.com/Jose85100/ColombiaDevelopment/issues/new/choose) para proponer evidencia, mejora, replicación o nueva iniciativa. Indicar criterio de cierre.
3. Un mantenedor del programa revisa pertinencia, permisos, dependencia y riesgo. Si la propuesta es viable, delimita problema y tareas; las tareas pueden ser contribuciones voluntarias o contratos financiados formalmente.
4. Reproducir con un baseline y pruebas; documentar resultado, sensibilidad, limitaciones y atribución. Aplicar la política de apertura antes de presentar cualquier aporte de terceros.
5. Revisar y aprobar por PR. Mantener registro de decisiones e historial. La publicación del sitio es un flujo separado.

### Gobernanza propuesta
- Mantenedor institucional: custodiar identidad, alcance, derechos y decisiones de apertura.
- Mantenedores de programa: priorización, especificaciones y revisión técnica.
- Revisores científicos/técnicos: contraste metodológico y resultados.
- Colaboradores: contribuciones trazables, reconocidas por autoría y versión.
- Cooperantes: financiación o asistencia acordada por entregables, sin control automático sobre la agenda o los resultados.

Los roles no implican nombramientos, presupuesto, convenios ni alianzas existentes.

## Orden de implementación

- P0: aprobar licencias y regla de contribución, validar derechos sobre activos, revisar CI, clarificar etiquetas y catálogo.
- P1: publicar issues reproducibles por programa (baseline, dato verificable, métrica, criterio de aceptación) y documentar los pasos de contribución en español e inglés.
- P2: seleccionar y aprobar uno o dos paquetes autónomos de la tabla de candidatos; validar reproducibilidad e impacto.
- P3: estructurar propuestas de financiación por paquetes de trabajo y buscar cooperantes según convocatoria.
- P4: sostener versiones, métricas de comunidad, mantenimiento y publicación de resultados.

No publicar una fecha, monto, alianza, piloto o nivel de madurez que no pueda sustentarse.
