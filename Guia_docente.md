# Guía docente | Lab 01 — 9 diciembre 2026
## Antes de la sesión
- Abrir PPT en modo presentador, dashboard local, CSV, README y navegador. Comprobar Zoom y compartir solo la ventana de aplicación. Confirmar huso horario de convocatoria.
- Ensayar sin filtros, probar API con una clave propia y modelo disponible; comprobar cuotas. No mostrar secretos en la grabación. Tener modo local listo.
- El objetivo no es repetir el fastbook ni resolver IMDb: enseñar el método con operaciones sintéticas.

## Guion de 60 minutos
| Minutos | Acción docente | Evidencia |
|---|---|---|
| 0–5 | Presentación y reto de negocio; pregunta en chat sobre informes repetitivos | Participación inicial |
| 5–15 | ALLO Fiber, Telenor, PayPal; atribuir cifras a Google Cloud | Diferenciar caso real de aplicación propuesta |
| 15–20 | Arquitectura y diccionario; explicar KPI | Una fila = incidencia cerrada |
| 20–25 | Abrir dashboard, filtrar Bilbao y restablecer | 55 y 600 registros |
| 25–29 | Consultas predefinidas sin API | Madrid 197; Finanzas 96231,26 € |
| 29–34 | Activar Gemini, preguntar coste por región | Madrid 147448,76 € |
| 34–38 | Preguntar coste por región y después «Ahora por sector» | Verificar cambio de agrupación |
| 38–43 | Preguntas sin datos y ambigüedad | Rechazo o aclaración; discutir errores |
| 43–50 | Dos o tres estudiantes explican prácticas, sin datos confidenciales | Métrica, agrupación, filtro, periodo |
| 50–55 | Publicación y transferencia al ejercicio IMDb | Checklist y evidencia |
| 55–60 | Dudas y cierre | Próxima acción individual |

## Banco de preguntas y verificación
Sin filtros, salvo indicación. En modo Gemini comprobar el JSON y los resultados; una respuesta errónea es una oportunidad de aprendizaje.
| Pregunta | Referencia |
|---|---|
| ¿Cuántas incidencias hay? | 600 |
| ¿Qué región tiene más incidencias? | Madrid, 197 |
| ¿Qué región tiene menos incidencias? | Bilbao, 55 |
| ¿Cuál es el coste total? | 473157,59 € |
| ¿Qué región tiene mayor coste? | Madrid, 147448,76 € |
| ¿Qué sector tiene mayor coste? | Finanzas, 96231,26 € |
| ¿Cuál es el SLA global? | 65,83 % |
| ¿Qué activo suma más indisponibilidad? | Plataforma digital, 654,82 h |
| ¿Qué mes tiene mayor coste? | Octubre, 64292,24 € |
| ¿Cuál es el beneficio neto? | No disponible |
| ¿Qué región es peor? | Pedir aclaración: peor según qué métrica |
| ¿Qué activo fallará mañana? | No disponible: no es un modelo predictivo |

## Transferencia a prácticas
Telefónica: incidencias por región; Redeia: horas por tipo de activo; Telefónica Tech / NTT Data: SLA; Mediolanum: incidencias de plataformas (sin datos financieros privados); PreZero: costes por ruta (requiere campo ruta); Elecnor: desviaciones de proyecto (requiere presupuesto); SEG Automotive / García Varona / Global Steel Wire / Siemens Induction / Formaspack: calidad, paradas, energía y desperdicio (requieren campos adicionales). Son ideas de aplicación, no casos confirmados de esas compañías.

## Transferencia al ejercicio oficial
Mantener el stack Gemini, Python, Streamlit, GitHub; sustituir CSV por IMDb del campus, examinar columnas reales, redefinir métricas, adaptar filtros y esquema del agente, probar preguntas claras y no respondibles. Documentar proceso en Word con capturas o vídeo profesional. No confundir esta guía con una rúbrica oficial.

## Solución de problemas
- `ModuleNotFoundError`: instalar con el Python de .venv, no con otro pip.
- No abre localhost: revisar terminal, copiar URL, comprobar puerto; Ctrl+C reinicia.
- 401/403: comprobar clave y proyecto; 404: comprobar modelo; 429: cuota o límite, no insistir repetidamente; error de red: usar modo local.
- JSON incorrecto o filtro no válido: reformular pregunta, revisar esquema. El motor rechaza operaciones no admitidas; verificar también significado del plan.
- Cambiar filtros: resultados del historial corresponden a filtros activos cuando se calcularon. Limpiar conversación al cambiar de escenario.

## Fuentes externas (consultadas 04/12/2026)
- https://cloud.google.com/customers/allo-fiber
- https://cloud.google.com/customers/telenor
- https://cloud.google.com/customers/paypal-looker-mcp
- https://cloud.google.com/blog/products/business-intelligence/looker-in-2026-gartner-analytics-and-bi-platforms-mq
- https://ai.google.dev/gemini-api/docs
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
- Material del campus: fastbook El uso de IA en Looker Studio y enunciado de dashboard IMDb.
