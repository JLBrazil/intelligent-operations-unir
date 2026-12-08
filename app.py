import os
import streamlit as st
import plotly.express as px
from analytics import load,calculate
from ai_agent import interpret
st.set_page_config(page_title='Intelligent Operations',page_icon='📊',layout='wide')
st.title('Intelligent Operations | Analítica conversacional')
st.caption('UNIR MERITIA · Lab 01 · Datos sintéticos, no pertenecen a ninguna empresa real')
df=load(); st.sidebar.header('Filtros del dashboard')
region=st.sidebar.selectbox('Región',['Todas']+sorted(df.region.unique().tolist()))
sector=st.sidebar.selectbox('Sector',['Todas']+sorted(df.sector.unique().tolist()))
d=df.copy()
if region!='Todas': d=d[d.region==region]
if sector!='Todas': d=d[d.sector==sector]
a,b,c,e=st.columns(4)
a.metric('Incidencias',len(d)); b.metric('Indisponibilidad',f'{d.horas_indisponibilidad.sum():,.1f} h'); c.metric('Coste',f'{d.coste_eur.sum():,.0f} €'); e.metric('SLA',f'{100*d.cumple_sla.mean():.1f}%' if len(d) else 'N/D')
l,r=st.columns(2)
l.plotly_chart(px.bar(d.groupby('region').size().reset_index(name='incidencias'),x='region',y='incidencias',title='Incidencias por región'),use_container_width=True)
r.plotly_chart(px.line(d.groupby('mes').coste_eur.sum().reset_index(),x='mes',y='coste_eur',markers=True,title='Coste mensual (€)'),use_container_width=True)
with st.expander('Examinar datos'): st.dataframe(d,use_container_width=True)
st.subheader('Pregunta a tus datos')
mode=st.radio('Modo',['Demostración sin API','Gemini API'],horizontal=True)
if 'previous' not in st.session_state: st.session_state.previous=None
if 'history' not in st.session_state: st.session_state.history=[]
if st.button('Limpiar conversación'): st.session_state.previous=None; st.session_state.history=[]
if mode=='Demostración sin API':
    st.info('Modo determinista: consultas predefinidas; no utiliza inteligencia artificial.')
    options={'¿Qué región tiene más incidencias?':('incidencias','region',1),'¿Qué sector tiene mayor coste?':('coste','sector',1),'¿Cómo evoluciona el coste por mes?':('coste','mes',12),'¿Cuál es el cumplimiento del SLA?':('sla','total',1),'¿Qué tipo de activo suma más indisponibilidad?':('indisponibilidad','tipo_activo',1)}
    question=st.selectbox('Consulta de demostración',list(options)); m,g,n=options[question]
    if st.button('Consultar'): 
        p=dict(metric=m,group=g,region='Todas',sector='Todas',limit=n,order='desc')
        try: st.session_state.history.append((question,p,calculate(d,p),'Reglas locales'))
        except ValueError as ex: st.warning(str(ex))
else:
    st.warning('La pregunta y el esquema se envían a Google; utiliza exclusivamente datos y preguntas no confidenciales.')
    try: secret=st.secrets.get('GEMINI_API_KEY','')
    except Exception: secret=''
    key=os.getenv('GEMINI_API_KEY') or secret or st.text_input('Clave API (no se guarda en el proyecto)',type='password')
    model=st.text_input('ID del modelo habilitado en tu cuenta','gemini-3.8-flash')
    question=st.chat_input('Ej.: ¿Qué región tiene mayor coste de mantenimiento?')
    if question:
        if not key: st.warning('Configura la clave API primero.')
        else:
            try:
                with st.spinner('Interpretando consulta...'): p=interpret(question,df,key,model,st.session_state.previous)
                if 'error' in p: st.warning(str(p['error']))
                else:
                    result=calculate(d,p); st.session_state.previous=p; st.session_state.history.append((question,p,result,'Gemini + cálculo local'))
            except Exception as ex: st.error(f'No se pudo completar la consulta ({type(ex).__name__}). Revisa clave, modelo, cuota, conexión o filtros. Usa el modo de demostración si es necesario.')
for q,p,result,source in st.session_state.history:
    with st.chat_message('user'): st.write(q)
    with st.chat_message('assistant'):
        st.caption(source+' · resultado calculado al formular la consulta, con los filtros activos entonces')
        st.dataframe(result,use_container_width=True)
        metric=p['metric']; group=p['group']; unit={'coste':'€','indisponibilidad':'h','sla':'%','incidencias':'registros'}[metric]
        st.write(f"{result.iloc[0][group]}: {result.iloc[0][metric]:,.2f} {unit} (primer resultado según el orden solicitado).")
        if len(result)>1: st.plotly_chart(px.bar(result,x=group,y=metric) if group!='mes' else px.line(result.sort_values('mes'),x=group,y=metric,markers=True),use_container_width=True)
        with st.expander('Plan verificable'): st.json(p)
