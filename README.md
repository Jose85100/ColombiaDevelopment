# ColombiaDevelopment

Repositorio técnico abierto de **Colombia Risk** (`https://colombiarisk.com/proyectos`): reúne propuestas estructuradas de política pública, arquitectura institucional y desarrollo económico —con código, modelos, diagramas, pruebas y supuestos explícitos— diseñadas para legisladores, reguladores, banca, gremios, inversionistas y academia, abiertas a contraste técnico bajo protocolo seguro.

## Cooperación y desarrollo abierto

ColombiaDevelopment busca que investigadores, desarrolladores, especialistas sectoriales, empresas y entidades puedan aportar evidencia, cuestionar hipótesis y construir componentes reproducibles de interés público. No es una copia de todos los activos de Colombia Risk. La apertura de cada archivo y sus derechos debe verificarse antes de reutilizarlo o redistribuirlo.

**English:** ColombiaDevelopment is Colombia Risk’s public-facing collaborative research and development repository. It brings together economic development, institutional design and reproducible technical proposals. Contributions, independent review and grant-funded work are organized around specific programs; public visibility does not automatically license the reuse of code, documents or data.

- [Catálogo de conocimiento y plataformas públicas](docs/PUBLIC_CATALOG.md) — referencias al Observatorio, publicaciones y herramientas.
- [Hoja de ruta para colaboración](docs/COMMUNITY_ROADMAP.md) — programas, ideas reservadas y tareas candidatas.
- [Política propuesta de apertura](docs/OPEN_RELEASE_POLICY.md) — selección, titularidad, licencias, atribución y seguridad.
- [Preparación de grants y cooperación](docs/FUNDING.md) — paquetes de trabajo, elegibilidad e impacto.

## Sistema de trabajo
- Publicación y síntesis ejecutiva: https://colombiarisk.com/proyectos
- Contraste técnico abierto y código reproducible: este repositorio (ver [CONTRIBUTING.md](CONTRIBUTING.md)).
- Seguridad y protección de datos: [SECURITY.md](SECURITY.md).

## Programas

| N.º | Programa | Estado y alcance |
|---|---|---|
| 01 | [Desarrollo territorial y económico](programs/01-territorial-development/README.md) | NOVDE, infraestructura, energía, conectividad y evaluación territorial |
| 02 | [Fraude, identidad y KYC](programs/02-fraud-identity/README.md) | Anomalías, grafos, señales de dispositivo, identidad sintética y defensa multicapa |
| 03 | [Riesgo y analítica judicial](programs/03-judicial-risk/README.md) | Provenance, eventos, entity resolution, supervivencia y exposición con revisión humana |
| 04 | [Agroindustria tecnificada y propiedad campesina](programs/04-agroindustry-farmer-ownership/README.md) | Capital privado, productividad, participación campesina y logística |
| 05 | [Integridad Pública Verificable](programs/05-public-integrity/README.md) | Anticorrupción, expediente criptográfico, hitos tokenizados, intranets y arquitecturas comparables |

Los códigos 06 (capital productivo y propiedad compartida) y 07 (sostenibilidad y coexistencia ecológica) aparecen en las plantillas de contraste como ideas; todavía no tienen un directorio de programa. Se mantienen reservados hasta completar su formulación.

## Organización

Cada programa concentra sus entregables y usa solo las subcarpetas que necesita:

- `architecture/`: diagramas y decisiones propias del programa.
- `docs/`: informes técnicos, supuestos y catálogos de datos.
- `notebooks/`: análisis reproducibles.
- `python/`, `cpp/`, `tests/`, `data/`, `examples/`: código, pruebas, datos de muestra y ejecuciones.

Los recursos transversales están en `shared/`; las reglas de investigación y ciclo de experimentos están en `docs/`. La estructura y comandos de desarrollo están definidos en `CMakeLists.txt`, `pyproject.toml` y `.github/workflows/ci.yml`.

## Madurez
R0 Idea → R1 Formulación → R2 Diseño → R3 Prototipo → R4 Validación → R5 Piloto.

Una idea en Drive no equivale a producto terminado. Cada resultado debe registrar fuente, hipótesis, datos/licencia, versión, pruebas, métricas, limitaciones y trazabilidad.

## Participación abierta, contraste técnico y seguridad

Las propuestas de este repositorio no son proyectos comerciales en ejecución de Colombia Risk ni ofertas de captación o inversión. Están abiertas al escrutinio público para mejorar su rigor antes de cualquier debate legislativo, regulatorio o de inversión:

- **Contraste de supuestos y cifras:** abre un Issue con la plantilla de contraste técnico citando fuentes oficiales verificables.
- **Ajustes reproducibles:** envía un Pull Request cumpliendo el checklist de [CONTRIBUTING.md](CONTRIBUTING.md) y superando las pruebas automáticas (`pytest`, `ctest` y escaneo de secretos `gitleaks`).
- **Seguridad y privacidad:** consulta [SECURITY.md](SECURITY.md). Prohibido subir datos personales (PII), expedientes sensibles, bases confidenciales o secretos.

No almacenar PII, expedientes sensibles, secretos ni datos confidenciales. Los productos comerciales de Colombia Risk y los activos no autorizados quedan fuera del perímetro de apertura. No confundir acceso público con permiso de reutilización; consultar la política propuesta de apertura.
