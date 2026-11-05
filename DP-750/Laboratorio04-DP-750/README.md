# DP-750 Lab 04 - Secure Unity Catalog Objects

## Descripción
Este repositorio contiene la documentación completa y las evidencias de ejecución del **Laboratorio 04: Secure Unity Catalog Objects** correspondiente al curso DP-750 (*Implement Data Engineering Solutions using Azure Databricks*).

El objetivo principal de este laboratorio es implementar mecanismos avanzados de seguridad y gobernanza de datos en **Azure Databricks Unity Catalog**, abordando los siguientes aspectos clave:
* **Control de Acceso Basado en Roles (RBAC):** Asignación y verificación de permisos jerárquicos a nivel de catálogo, esquema y tabla para grupos de usuarios (`retail-analysts`).
* **Filtrado de Filas (Row Level Security):** Creación y aplicación de funciones SQL dinámicas (`ROW FILTER`) para restringir la visibilidad de registros de clientes según la región y el usuario activo.
* **Enmascaramiento de Columnas (Column Masking):** Protección de datos de carácter personal (PII) mediante funciones SQL (`SET MASK`) sobre columnas sensibles como correos electrónicos.
* **Gestión de Secretos con Azure Key Vault:** Creación de un *Secret Scope* respaldado por Azure Key Vault para recuperar credenciales y claves de API de forma segura dentro de Python y SQL sin exponer información confidencial (`[REDACTED]`).

---

## Estructura del Repositorio

```text
Laboratorio04-DP-750/
│
├── images/                                           # Carpeta con las capturas de pantalla de los pasos y resultados
│   └── media/                                        # Imágenes de evidencias del laboratorio
│       ├── image1.png
│       ├── image2.png
│       └── ...
│
├── DP-750 Lab 04 - Secure Unity Catalog Objects.md   # Documentación del laboratorio en formato Markdown
├── DP-750 Lab 04 - Secure Unity Catalog Objects.pdf  # Documentación del laboratorio exportada a PDF con evidencias
└── README.md                                         # Descripción general y estructura del proyecto
```

---

## Resumen de Tareas Realizadas

1. **Importación del Cuaderno:** Configuración del entorno de ejecución Serverless Compute e importación del notebook de trabajo.
2. **Control de Acceso (Exercise 1):** Creación del catálogo `retail_catalog`, esquema `security_lab` y tabla Delta `customers`, concediendo privilegios `SELECT` al grupo `retail-analysts`.
3. **Filtrado por Región (Exercise 2):** Implementación de la función `region_filter` para limitar la consulta de filas por región en función de la identidad del usuario (`current_user()`).
4. **Protección PII (Exercise 3):** Implementación de la función `mask_email` sobre la columna `email` para ocultar la información personal a usuarios no autorizados.
5. **Integración de Secretos (Exercise 4):** Despliegue de un Azure Key Vault, almacenamiento del secreto `loyalty-api-key`, vinculación mediante Secret Scope (`retail-kv-scope`) y lectura segura con `dbutils.secrets` y `secret()`.
6. **Limpieza (Cleanup):** Eliminación de objetos de prueba y revocación de políticas al finalizar la práctica.