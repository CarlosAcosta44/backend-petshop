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

## 🗄 Configuración de la Base de Datos en pgAdmin

> Sigue estos pasos **antes** de configurar el proyecto para crear la base de datos de PostgreSQL.

### Paso 1: Abrir pgAdmin
1. Busca **pgAdmin 4** en el menú de inicio y ábrelo.
2. Se abrirá en tu navegador (normalmente en `http://127.0.0.1/pgadmin4`).
3. Inicia sesión con la contraseña maestra que configuraste al instalar PostgreSQL.

### Paso 2: Conectar al servidor de PostgreSQL
1. En el panel izquierdo, despliega **Servers**.
2. Verás un servidor llamado **PostgreSQL 15** (o el número de versión que instalaste).
3. Haz clic derecho sobre él → **Connect to Server**.
4. Ingresa la contraseña del usuario `postgres` que definiste durante la instalación.

### Paso 3: Crear la base de datos
1. Con el servidor conectado, haz clic derecho sobre **Databases** → **Create** → **Database...**.
2. En el campo **Database**, escribe:
   ```
   petshop_db
   ```
3. En el campo **Owner**, selecciona **postgres** (o el usuario que prefieras).
4. Haz clic en **Save**.

✅ La base de datos `petshop_db` ya está creada.

### Paso 4: (Opcional) Crear un usuario específico para la app
Para buenas prácticas, es recomendable no usar el usuario `postgres` directamente:

1. En el panel izquierdo, despliega **Login/Group Roles**.
2. Haz clic derecho → **Create** → **Login/Group Role...**.
3. Pestaña **General**: asigna el nombre, por ejemplo: `petshop_user`.
4. Pestaña **Definition**: escribe la contraseña que quieras, por ejemplo: `petshop123`.
5. Pestaña **Privileges**: activa **Can login** y **Superuser** (para desarrollo).
6. Haz clic en **Save**.
7. Vuelve a la base de datos `petshop_db`, haz clic derecho → **Properties** → pestaña **General** → cambia el **Owner** a `petshop_user`.

### Paso 5: Anotar los datos de conexión
Tendrás que poner estos valores en tu archivo `.env`:

| Variable | Valor de ejemplo |
|---|---|
| `DB_NAME` | `petshop_db` |
| `DB_USER` | `postgres` o `petshop_user` |
| `DB_PASSWORD` | tu contraseña |
| `DB_HOST` | `localhost` |
| `DB_PORT` | `5432` |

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
