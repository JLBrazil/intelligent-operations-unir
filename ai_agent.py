import json
from analytics import GROUPS, METRICS

def interpret(question,df,key,model,previous=None):
    from google import genai
    from google.genai import types
    schema={'metric':list(METRICS),'group':GROUPS,'region':['Todas']+sorted(df.region.unique().tolist()),'sector':['Todas']+sorted(df.sector.unique().tolist()),'limit':'integer 1..50','order':['asc','desc']}
    prompt=f'''Eres un traductor de preguntas analíticas a planes JSON, no un calculador. Devuelve exactamente las seis claves del esquema {json.dumps(schema,ensure_ascii=False)}. El SLA es porcentaje de incidencias resueltas a tiempo; coste e indisponibilidad son sumas; incidencias es recuento. Todas las filas son incidencias cerradas. Para totales usa group=total; por mes usa mes. Filtros no mencionados: Todas. Para preguntas de seguimiento conserva el contexto pertinente del plan anterior: {json.dumps(previous,ensure_ascii=False)}. Si la pregunta es ambigua, causal, predictiva o no representable (p.ej. ingresos, filtro temporal específico), devuelve únicamente {{"error":"explicación breve en español"}}. No ejecutes código ni inventes resultados. Pregunta del usuario: {json.dumps(question,ensure_ascii=False)}'''
    client=genai.Client(api_key=key)
    response=client.models.generate_content(model=model,contents=prompt,config=types.GenerateContentConfig(response_mime_type='application/json'))
    return json.loads(response.text)
