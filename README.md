# TopicosBI · Proyecto MongoDB

Proyecto educativo de Inteligencia de Negocios con Python, MongoDB y pandas.

## Inicio rápido (Windows, PowerShell)

Desde la raíz del proyecto, crea y activa el entorno virtual.

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

Instala las dependencias.

```powershell
python -m pip install -r requirements.txt
```

Crea el archivo de configuración.

```powershell
Copy-Item .env.example .env
```

Edita `.env` con los valores de tu conexión. Para MongoDB local, configura `MONGODB_URI` y `MONGODB_NAME`. Para Atlas, configura `MONGODB_URI_ATLAS` y `MONGODB_NAME` y comprueba que `notebook/connect.py` lea `MONGODB_URI_ATLAS` si deseas usar Atlas. Mantén `.env` fuera del repositorio.

Ejecuta el ejemplo de inserción.

```powershell
python notebook/inserts.py
```

El script inserta documentos en la base configurada. Repetirlo puede duplicar libros.

## Estructura

- `notebook/` contiene los scripts de conexión y operaciones MongoDB.
- `notebooks/` contiene el tutorial interactivo con pandas.
- `data/` contiene los datos de muestra y el script de carga, si se han añadido.

Para los gráficos del tutorial instala también Matplotlib si aún no está en `requirements.txt`.

```powershell
python -m pip install matplotlib
```
