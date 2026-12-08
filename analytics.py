from pathlib import Path
import pandas as pd
DATA=Path(__file__).parent/'data'/'operations.csv'
METRICS={'incidencias':'count','coste':'coste_eur','indisponibilidad':'horas_indisponibilidad','sla':'cumple_sla'}
GROUPS=['total','region','sector','mes','gravedad','tipo_activo']
def load():
    return pd.read_csv(DATA)
def calculate(df,plan):
    if not isinstance(plan,dict) or set(plan)!={'metric','group','region','sector','limit','order'}: raise ValueError('Plan no válido')
    m,g=plan['metric'],plan['group']; n=plan['limit']; order=plan['order']
    if m not in METRICS or g not in GROUPS or type(n)!=int or not 1<=n<=50 or order not in ['asc','desc']: raise ValueError('Operación no admitida')
    d=df.copy()
    for k in ['region','sector']:
        v=plan[k]
        if v!='Todas':
            if v not in load()[k].unique(): raise ValueError('Filtro desconocido')
            d=d[d[k]==v]
    if d.empty: raise ValueError('No hay registros para estos filtros')
    if g=='total': d=d.assign(total='Total')
    gb=d.groupby(g,dropna=False)
    if m=='incidencias': result=gb.size()
    elif m=='sla': result=gb['cumple_sla'].mean()*100
    else: result=gb[METRICS[m]].sum()
    return result.sort_values(ascending=order=='asc').head(n).rename(m).reset_index()
