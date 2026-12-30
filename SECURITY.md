# Política de seguridad y privacidad — ColombiaDevelopment

**ColombiaDevelopment** es un repositorio abierto de modelos, prototipos y propuestas técnicas de **Colombia Risk** (`https://colombiarisk.com/proyectos`). La apertura al contraste técnico opera bajo controles estrictos de seguridad y protección de datos.

---

## 1. Qué nunca debe existir en este repositorio

1. **Datos personales (PII):** nombres no públicos, documentos de identidad, direcciones, teléfonos, correos personales, historiales crediticios individuales ni expedientes judiciales reservados (Ley 1581 de 2012 de Colombia).
2. **Información confidencial o bajo reserva:** bases privadas de entidades financieras, contratos no públicos, secretos empresariales o información sujeta a reserva legal.
3. **Credenciales y secretos:** llaves API, tokens OAuth, llaves SSH, contraseñas, certificados privados o archivos `.env`.

Cualquier *Issue* o *Pull Request* que contenga PII, información reservada o credenciales debe rechazarse y gestionarse como incidente: contener la exposición, restringir su difusión, notificar al mantenedor y coordinar la remediación. Eliminar un archivo o reescribir el historial no garantiza retirar copias ya descargadas.

---

## 2. Controles automáticos y de gobierno

- **Escaneo de secretos:** todos los *push* y *Pull Requests* pasan por verificación automática con `gitleaks`.
- **Pruebas obligatorias (CI):** todo cambio de código debe superar las suites de pruebas en Python (`pytest`) y C++ (`ctest`).
- **Revisión humana obligatoria:** ningún aporte externo se fusiona sin revisión y aprobación explícita de mantenedores.
- **Aislamiento de producción:** `ColombiaDevelopment` es un entorno de laboratorio abierto independiente del servidor de `colombiarisk.com`. Ninguna contribución externa despliega código ni activos directamente en producción.

---

## 3. Divulgación responsable de vulnerabilidades

Si detectas una vulnerabilidad técnica, una posible fuga de datos, PII expuesto accidentalmente o un riesgo de seguridad:

- **No abras un Issue público.**
- Escribe en privado a **`contacto@colombiarisk.com`** con el asunto **`Seguridad - ColombiaDevelopment`**, describiendo:
  - el archivo, commit o componente afectado,
  - los pasos mínimos para reproducir o verificar el hallazgo,
  - el impacto potencial estimado.

Acusaremos recibo y coordinaremos la remediación antes de cualquier divulgación pública.
