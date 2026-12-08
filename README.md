# Intelligent Operations — Lab 01
Ejemplo educativo UNIR MERITIA. 600 incidencias ficticias, enero–noviembre 2026. No son datos de ninguna empresa. El ejercicio IMDb del campus es independiente.

## Windows / PowerShell
Descomprime el ZIP. Abre PowerShell dentro de la carpeta Lab01_Analytics (no en C:\). Ejecuta una línea cada vez:
```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Abre http://localhost:8501 si no se abre solo. Ctrl+C detiene el servidor. El modo demostración funciona sin API después de instalar dependencias. Si python no se reconoce, instala Python 3.11 o 3.12 desde python.org y activa PATH.

## Gemini
1. En https://aistudio.google.com/apikey crea una clave de un proyecto autorizado. Comprueba cuotas y modelos en https://ai.google.dev/gemini-api/docs/pricing y https://ai.google.dev/gemini-api/docs/models.
2. Selecciona Gemini API en la aplicación e introduce la clave en el campo oculto. Alternativamente copia `.streamlit/secrets.example.toml` como `.streamlit/secrets.toml` y sustituye el marcador. Nunca publiques ese archivo.
3. Introduce un ID de modelo disponible en tu cuenta. El valor inicial es orientativo. Pregunta «¿Qué región tiene más incidencias?»; debe resultar Madrid, 197 (sin filtros).
4. Gemini recibe pregunta, esquema y contexto previo; devuelve JSON. Python valida la operación y calcula sobre el CSV. No se ejecuta código generado. El alcance se limita a cuatro métricas, agrupaciones y filtros de región/sector. No ofrece predicciones ni causalidad.
5. Si hay error de clave, cuota, modelo o red, usa demostración sin API. Las respuestas de este modo no son IA. Para seguimiento cambia a Gemini y prueba «Ahora por sector»; verifica el plan y los filtros. Limpia conversación al cambiar de caso.

## GitHub y Streamlit
Crea repositorio (preferiblemente privado), sube app.py, analytics.py, ai_agent.py, requirements.txt, data/, .gitignore y README.md. No subas .venv ni claves. En https://share.streamlit.io/ conecta GitHub, selecciona repositorio/rama y app.py. En Advanced settings/Secrets introduce GEMINI_API_KEY si procede. No publiques una app con clave propia de acceso ilimitado a terceros: restringe acceso y cuotas o utiliza el modo local. No compartas datos de prácticas ni información sensible. Documentación: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy y https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management.

## Diccionario y validación
Una fila = una incidencia cerrada. `id` único; `fecha`, `mes` ISO; `region`, `sector`, `tipo_activo`, `gravedad` categóricos; `horas_indisponibilidad`, `horas_resolucion`, `sla_objetivo_h` en horas; `coste_eur` en euros; `cumple_sla` 1 si resolución <= objetivo, 0 si no. Sumar horas no equivale a indisponibilidad global del sistema (pueden solaparse). SLA = media de indicador binario ×100. Sin filtros: 600 incidencias; 473157,59 €; 3319,90 h; SLA 65,83%. Madrid 197; Finanzas coste 96231,26 €; Plataforma digital 654,82 h. Bilbao 55 incidencias. No se puede calcular beneficio ni predecir fallos futuros. Las pruebas unitarias verifican el motor, no la conexión a Gemini.
