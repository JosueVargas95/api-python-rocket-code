# Plan de Despliegue en GCP - Backend Python (FastAPI)

Este documento describe cómo se desplegaría el backend Python en Google Cloud Platform, siguiendo buenas prácticas de arquitectura y escalabilidad.

---

## 1. Servicios de GCP a usar

- **Compute Engine / Cloud Run**:  
  Desplegar la API de FastAPI como contenedor Docker o como servicio serverless.  
  - **Cloud Run**: recomendado para microservicios, escalado automático y administración mínima.
  - **Compute Engine**: más control sobre la máquina virtual, pero requiere gestión de infraestructura.

- **Secret Manager**:  
  Para almacenar las variables sensibles como JWT secret, API keys o credenciales.

- **Cloud Logging**:  
  Registro centralizado de logs de la aplicación.

- **Cloud Monitoring**:  
  Métricas de rendimiento, alertas y monitoreo de la salud de la app.

---
