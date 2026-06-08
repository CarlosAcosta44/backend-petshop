# 🐾 PetShop Inventory — Backend (Django REST Framework)

API REST construida con **Django 5** y **Django REST Framework** para gestionar el inventario completo de una tienda de mascotas. Implementa autenticación mediante **JWT**, gestión de roles y un modelo de datos profesional.

---

## 📋 Tabla de Contenidos

- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Arquitectura del Proyecto](#arquitectura-del-proyecto)
- [Requisitos Previos](#requisitos-previos)
- [Configuración de la Base de Datos en pgAdmin](#configuración-de-la-base-de-datos-en-pgadmin)
- [Instalación y Configuración](#instalación-y-configuración)
- [Variables de Entorno](#variables-de-entorno)
- [Ejecutar el Servidor](#ejecutar-el-servidor)
- [Endpoints Disponibles](#endpoints-disponibles)
- [Flujo de Git Flow](#flujo-de-git-flow)

---

## 🛠 Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|---|---|---|
| Python | 3.11+ | Lenguaje base |
| Django | 5.x | Framework web |
| Django REST Framework | 3.14+ | Construcción de APIs |
| PostgreSQL | 15+ | Base de datos en producción |
| psycopg2-binary | 2.9+ | Conector Python → PostgreSQL |
| SimpleJWT | 5.3+ | Autenticación con tokens JWT |
| django-cors-headers | 4.3+ | Permitir peticiones desde el frontend |
| django-filter | 23+ | Filtros avanzados en los endpoints |
| Pillow | 10+ | Manejo de imágenes (fotos de productos) |
| python-dotenv | 1.0+ | Carga de variables de entorno |

---

## 🏗 Arquitectura del Proyecto

```
backend-petshop/
├── core/                    # Configuración principal de Django
│   ├── settings.py          # Configuración global (DB, JWT, CORS, etc.)
│   ├── urls.py              # URLs raíz del proyecto
│   └── wsgi.py
├── apps/                    # Módulos de la aplicación
│   ├── users/               # Modelo de usuario personalizado y autenticación
│   ├── categories/          # Categorías de productos
│   ├── suppliers/           # Proveedores
│   ├── products/            # Inventario: productos, stock, movimientos
│   └── sales/               # Ventas y punto de venta
├── manage.py
├── requirements.txt
├── .env                     # Variables de entorno (NO subir al repo)
└── .env.example             # Plantilla de variables de entorno
```

### Módulos de la API

- **`users`**: Modelo `CustomUser` con campo `role` (`admin` / `employee`). Endpoints de login, refresh de token y perfil.
- **`categories`**: CRUD de categorías con contador de productos asociados.
- **`suppliers`**: CRUD de proveedores.
- **`products`**: CRUD de productos con gestión de stock, movimientos de inventario y alertas de stock bajo.
- **`sales`**: Registro de ventas con múltiples ítems y actualización automática de stock.

---

## ✅ Requisitos Previos

Antes de instalar, asegúrate de tener:

- [ ] **Python 3.11 o superior** → [Descargar](https://www.python.org/downloads/)
- [ ] **pip** (incluido con Python)
- [ ] **PostgreSQL 15+** → [Descargar](https://www.postgresql.org/download/)
- [ ] **pgAdmin 4** → [Descargar](https://www.pgadmin.org/download/) (incluido con PostgreSQL)
- [ ] **Git**

---

## 🗄 Base de Datos

### SQLite (Por defecto — Recomendado para desarrollo local)

**No requiere ninguna instalación adicional.** SQLite viene integrado con Python y funciona de inmediato. Simplemente deja las variables de base de datos vacías en tu `.env` (ya está así por defecto):

```env
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=5432
```

El archivo de base de datos se creará automáticamente como `db.sqlite3` en la raíz del proyecto cuando ejecutes las migraciones.

---

### PostgreSQL (Opcional — Solo para producción o si tienes pgAdmin disponible)

Si en el futuro quieres migrar a PostgreSQL, sigue estos pasos:

#### Paso 1: Abrir pgAdmin
1. Busca **pgAdmin 4** en el menú de inicio y ábrelo.
2. Inicia sesión con la contraseña maestra que configuraste al instalar PostgreSQL.

#### Paso 2: Crear la base de datos
1. Clic derecho en **Databases** → **Create** → **Database...**
2. Nombre: `petshop_db` → Clic en **Save**.

#### Paso 3: Actualizar el `.env`
```env
DB_NAME=petshop_db
DB_USER=postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
```

#### Paso 4: Descomentar psycopg2 en requirements.txt
```text
psycopg2-binary>=2.9,<3.0
```

Luego reinstala: `pip install -r requirements.txt`

---

## ⚙️ Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/CarlosAcosta44/backend-petshop.git
cd backend-petshop
```

### 2. Crear y activar el entorno virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar en Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Activar en Windows (CMD)
venv\Scripts\activate.bat

# Activar en macOS / Linux
source venv/bin/activate
```

> ⚠️ Sabrás que el entorno está activo cuando veas `(venv)` al inicio de la línea en la terminal.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
# Copiar el archivo de ejemplo
copy .env.example .env      # Windows
cp .env.example .env        # macOS/Linux
```

Luego abre el archivo `.env` y rellena los valores con los datos de tu base de datos:

```env
SECRET_KEY=django-insecure-CAMBIA-ESTO-POR-UNA-CLAVE-SEGURA
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000

DB_NAME=petshop_db
DB_USER=postgres
DB_PASSWORD=tu_contraseña_aqui
DB_HOST=localhost
DB_PORT=5432
```

### 5. Aplicar las migraciones (crear tablas en la BD)

```bash
python manage.py migrate
```

Este comando creará automáticamente todas las tablas del proyecto en la base de datos `petshop_db`.

### 6. Crear el superusuario administrador

```bash
python manage.py createsuperuser
```

Sigue las instrucciones para definir:
- **Username**: `admin` (o el que prefieras)
- **Email**: tu correo
- **Password**: una contraseña segura

---

## 🚀 Ejecutar el Servidor

```bash
python manage.py runserver
```

El servidor estará disponible en: **http://localhost:8000**

El panel de administración de Django estará en: **http://localhost:8000/admin**

---

## 🔗 Endpoints Disponibles

| Módulo | URL Base | Descripción |
|---|---|---|
| Auth | `/api/auth/login/` | Obtener tokens JWT |
| Auth | `/api/auth/refresh/` | Refrescar el token de acceso |
| Auth | `/api/auth/me/` | Perfil del usuario autenticado |
| Auth | `/api/auth/logout/` | Cerrar sesión |
| Usuarios | `/api/users/` | CRUD de usuarios |
| Categorías | `/api/categories/` | CRUD de categorías |
| Proveedores | `/api/suppliers/` | CRUD de proveedores |
| Productos | `/api/products/` | CRUD de productos |
| Productos | `/api/products/low-stock/` | Productos con stock bajo |
| Ventas | `/api/sales/` | CRUD de ventas |
| Reportes | `/api/reports/dashboard/` | Estadísticas generales |
| Reportes | `/api/reports/sales-by-month/` | Ventas agrupadas por mes |
| Reportes | `/api/reports/top-products/` | Productos más vendidos |

> Todos los endpoints (excepto login y refresh) requieren el header:
> ```
> Authorization: Bearer <access_token>
> ```

---

## 🌿 Flujo de Git Flow

Este proyecto sigue la metodología **Git Flow** con commits semánticos.

### Ramas principales
- `main` → Código en producción estable.
- `develop` → Rama de integración. Todas las features se fusionan aquí.

### Ramas de trabajo
- `feature/nombre-funcionalidad` → Para cada nueva funcionalidad.

### Tipos de commits semánticos
| Prefijo | Uso |
|---|---|
| `feat:` | Nueva funcionalidad |
| `fix:` | Corrección de errores |
| `chore:` | Configuración, dependencias |
| `refactor:` | Refactorización de código |
| `docs:` | Cambios en documentación |
| `ui:` | Cambios visuales |

### Flujo de trabajo
```bash
# 1. Siempre partir desde develop actualizado
git checkout develop
git pull origin develop

# 2. Crear la rama de tu funcionalidad
git checkout -b feature/mi-funcionalidad

# 3. Hacer tus cambios y commits
git add .
git commit -m "feat(modulo): descripcion del cambio"

# 4. Subir la rama
git push -u origin feature/mi-funcionalidad

# 5. Crear un Pull Request en GitHub hacia develop
# 6. Revisar y hacer Merge en GitHub
```
