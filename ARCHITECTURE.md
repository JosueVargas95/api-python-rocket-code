
---

## **ARCHITECTURE.md** – Justificación y decisiones técnicas

```markdown
# Arquitectura del Backend

- **config/**  
  Contiene la configuración general de la aplicación, como variables de entorno y constantes globales, desacoplando la lógica de negocio de los detalles de configuración.

- **middlewares/**  
  Intercepta requests/responses para autenticación, autorización, logging u otras funciones transversales, manteniendo el código de negocio limpio.

- **models/**  
  Entidades del dominio (`Issue`) y sus reglas de negocio, sin depender de frameworks ni bases de datos.

- **routes/**  
  Exponen los endpoints de la API. Traducen solicitudes HTTP a llamadas a casos de uso, desacoplando la capa externa de la lógica interna.

- **schemas/**  
  Validación y serialización de datos con Pydantic para garantizar consistencia antes de que los datos lleguen a la lógica de negocio.

- **utils/**  
  Funciones auxiliares y servicios que no forman parte del dominio pero son necesarios, como JWT o hashing de contraseñas.

- **main.py**  
  Inicializa FastAPI, registra routers y middlewares. Mantener esta lógica separada permite que la configuración del framework no contamine la lógica de negocio.

---

## Principios aplicados

1. **Aislamiento del dominio:** Las entidades y reglas de negocio están separadas de cualquier detalle de framework o infraestructura.  
2. **Desacoplamiento:** Los routers y middlewares son adaptadores que interactúan con los casos de uso, sin que la lógica del dominio dependa de ellos.  
3. **Escalabilidad y mantenibilidad:** Permite agregar nuevas funcionalidades sin afectar el dominio.  
4. **Testabilidad:** La lógica de negocio puede ser testeada de forma independiente usando directamente los modelos y utilidades.
