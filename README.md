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

<img width="223" height="140" alt="activación del entorno" src="https://github.com/user-attachments/assets/ab44168b-29c9-4e04-bb49-be9f07a24959" />


Instalación de dependencias
 
<img width="611" height="323" alt="instalación + requirements txt creado" src="https://github.com/user-attachments/assets/65b35a89-8bf9-404b-84e2-5cc1171dc52c" />


 Ejecución del sistema

<img width="303" height="398" alt="ejecución del sistema funcionando" src="https://github.com/user-attachments/assets/3463aa65-cf87-49dd-89ea-4c7445570a76" />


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
