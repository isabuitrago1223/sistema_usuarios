# Sistema de Usuarios - Python Modular

##  Descripción del proyecto
Este proyecto es un sistema de gestión de usuarios desarrollado en Python, aplicando buenas prácticas de programación como:

- Modularización del código
- Uso de entornos virtuales
- Gestión de dependencias
- Variables de entorno con python-dotenv
- Manejo de validaciones y excepciones

---

##  Tecnologías utilizadas
- Python 3
- pip
- venv (entorno virtual)
- python-dotenv
- Git y GitHub

---

##  Estructura del proyecto
sistema_usuarios/
│── app/
│ │── usuarios/
│ │ ├── gestor.py
│ │ ├── validaciones.py
│ │
│ │── config/
│ ├── settings.py
│
│── main.py
│── .env
│── .env.example
│── requirements.txt
│── README.md

---

##  Instalación del proyecto

### 1. Clonar repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd sistema_usuarios

---
 
2. Crear entorno virtual
python -m venv venv

---

3. Activar entorno virtual
venv\Scripts\activate

---

4. Instalar dependencias
pip install -r requirements.txt

## Variables de entorno

Este proyecto utiliza variables de entorno para configuración segura.

📄 Archivo .env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin

---- 

Archivo .env.example
APP_NAME=
APP_VERSION=
ADMIN_USER=

---

Funcionalidades del sistema
Registrar usuarios
Listar usuarios
Buscar usuarios
Validar nombre y edad
Manejo de errores con excepciones
Menú interactivo por consola

---

Modularización del proyecto

El sistema está dividido en módulos:

gestor.py → lógica del sistema (CRUD de usuarios)
validaciones.py → reglas de validación
settings.py → carga de variables de entorno
main.py → ejecución del sistema

---

Evidencias del sistema
 
 // Creación del entorno virtual coon el venv

![captura](imagenes/activación%20del%20entorno.png)

Instalación de dependencias
 
 ![captura](imagenes/instalación%20+%20requirements.txt%20creado.png)

 Ejecución del sistema

![captura](imagenes/archivo%20.env%20abierto.png)

--- 

Reflexión del proyecto
Ventajas de modularizar:
Código más ordenado
Fácil mantenimiento
Reutilización de componentes
Importancia de entornos virtuales:
Aislan dependencias
Evitan conflictos entre proyectos
Uso de variables de entorno:
Mayor seguridad/
Separación de configuración y código