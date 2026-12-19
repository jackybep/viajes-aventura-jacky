# Viajes Aventura — aporte de Jacky

Repositorio personal con mi trabajo para el proyecto en equipo **Viajes Aventura**
(Evaluación ES3, Unidad 4, Programación Orientada a Objeto Seguro, INACAP).
Sistema en Python para una agencia de viajes: destinos, paquetes turísticos,
usuarios con inicio de sesión y reservas con historial.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `codigo/` | Código del sistema en Python |
| `diagramas/` | Diagramas UML y BPMN |
| `informe/` | Informe técnico del proyecto (`.docx`) |

### `codigo/`

| Ruta | Qué es |
|---|---|
| `main.py` | Menús de consola; punto de entrada del programa |
| `model/` | Clases del dominio (`Usuario`, `Destino`, `PaqueteTuristico`, `PaqueteDestino`, `Reserva`), conexión a la BD (`ConexionBDD.py`) y hash de contraseñas con bcrypt (`Seguridad.py`) |
| `controller/` | Operaciones con la base de datos de cada entidad (consultas SQL parametrizadas) |
| `sql/viajes_bd.sql` | Script que crea la base de datos `viajes_bd` y sus tablas en MySQL |
| `requirements.txt` | Librerías necesarias (`bcrypt`, `mysql-connector-python`) |

**Cómo ejecutarlo**

1. Ejecutar `codigo/sql/viajes_bd.sql` en MySQL (por ejemplo en phpMyAdmin, pestaña SQL).
2. Instalar las dependencias: `pip install -r codigo/requirements.txt`
3. Entrar a la carpeta y ejecutar: `cd codigo` y luego `python main.py`

La contraseña de MySQL no está escrita en el código: se lee de la variable de entorno
`VIAJES_BD_CONTRASENA` o el programa la pide al iniciar, sin mostrarla en pantalla.

### `diagramas/`

| Archivo | Qué es | Cómo abrirlo |
|---|---|---|
| `Diagrama-viajes-intermedia-corregido.drawio` | Diagrama de clases UML: página 1 clases del dominio, página 2 tablas de la base de datos | [app.diagrams.net](https://app.diagrams.net) |
| `Diagrama-casos-de-uso.drawio` | Diagrama de casos de uso (cliente y administrador) | app.diagrams.net |
| `BPMN-Viajes-Aventura-completo.bpm` / `.png` | BPMN del proceso completo: carriles Cliente, Sistema y Administrador | Bizagi Modeler (`.bpm`) o cualquier visor de imágenes (`.png`) |

## Notas

- Este repositorio no contiene contraseñas, bases de datos ni entornos virtuales (ver `.gitignore`).
