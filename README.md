# Django Backend

Proyecto backend desarrollado con **Django** para la materia de Desarrollo Web (UEES).

## 📋 Requisitos previos

- [Python 3.10+](https://www.python.org/downloads/) (marca *"Add Python to PATH"* al instalar)
- pip (viene incluido con Python)
- Git

## 🚀 Instalación y configuración

### 1. Clonar el repositorio

```powershell
git clone <url-del-repositorio>
cd django_backend
```

### 2. Crear el entorno virtual

```powershell
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

> Si aparece un error de *execution policy*, ejecuta una sola vez:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

**Linux / macOS:**

```bash
source venv/bin/activate
```

Sabrás que está activo cuando veas `(venv)` al inicio de la línea de la terminal.

### 4. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 5. Aplicar las migraciones

```powershell
python manage.py migrate
```

### 6. Crear un superusuario (opcional, para el panel de administración)

```powershell
python manage.py createsuperuser
```

## ▶️ Ejecutar el servidor

```powershell
python manage.py runserver
```

El proyecto estará disponible en: http://127.0.0.1:8000/

- Panel de administración: http://127.0.0.1:8000/admin/

## 📦 Guardar dependencias

Cada vez que instales una librería nueva, actualiza el archivo de dependencias:

```powershell
pip freeze > requirements.txt
```

## 📁 Estructura del proyecto

```
django_backend/
├── venv/                 # Entorno virtual (NO se sube a Git)
├── manage.py             # Utilidad de línea de comandos de Django
├── requirements.txt      # Dependencias del proyecto
├── .gitignore
└── README.md
```

## 👤 Autor

Hector L. — UEES, Desarrollo Web, Ordinario I 2026
