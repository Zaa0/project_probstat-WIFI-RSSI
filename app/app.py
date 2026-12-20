import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title='Wi-Fi RSSI Indoor', page_icon='📶', layout='wide')
st.markdown('''<style>
.main {background:#f7f9fc}.block-container {padding-top:2rem}
[data-testid="stMetric"] {background:white;border:1px solid #dfe7f1;padding:16px;border-radius:12px;box-shadow:0 2px 8px #153e5c12}
h1,h2,h3 {color:#123b5d}
</style>''', unsafe_allow_html=True)

st.title('📶 Wi-Fi RSSI Indoor Analytics')
st.caption('UJIIndoorLoc • Probabilitas dan Statistika • Kelompok IV')
with st.sidebar:
    st.header('Data')
    uploaded=st.file_uploader('Unggah CSV (opsional)',type='csv')
    st.info('Nilai 100 diperlakukan sebagai access point tidak terdeteksi.')

if uploaded is not None:
    df=pd.read_csv(uploaded)
else:
    st.warning('Unggah TrainingData.csv atau dataset_cleaned.csv untuk memulai analisis.')
    st.stop()
wap=[c for c in df.columns if c.startswith('WAP')]
if not wap:
    st.error('Kolom WAP001–WAP520 tidak ditemukan.'); st.stop()
raw=df[wap].copy()
# cleaned files may already contain NaN; original files use 100
measured=raw.replace(100,np.nan)
avg=measured.mean(axis=1)
count=measured.notna().sum(axis=1)
valid=avg.dropna()

c1,c2,c3,c4=st.columns(4)
c1.metric('Observasi',f'{len(df):,}')
c2.metric('WAP',f'{len(wap):,}')
c3.metric('Rata-rata RSSI',f'{valid.mean():.2f} dBm' if len(valid) else '-')
c4.metric('AP terdeteksi',f'{count.mean():.2f}')

st.divider()
tab1,tab2,tab3=st.tabs(['Distribusi RSSI','Gedung & Lantai','Data & Catatan'])
with tab1:
    a,b=st.columns(2)
    with a:
        fig=px.histogram(valid,x=valid.values,nbins=40,title='Distribusi Rata-rata RSSI',labels={'x':'RSSI (dBm)','y':'Frekuensi'},template='plotly_white')
        st.plotly_chart(fig,use_container_width=True)
    with b:
        fig=px.histogram(x=count,title='Distribusi Jumlah AP Terdeteksi',labels={'x':'Jumlah AP','y':'Frekuensi'},template='plotly_white')
        st.plotly_chart(fig,use_container_width=True)
with tab2:
    work=pd.DataFrame({'rata_rata_rssi':avg,'jumlah_ap_terdeteksi':count})
    for col in ['BUILDINGID','FLOOR']:
        if col in df: work[col]=df[col]
    if 'BUILDINGID' in work:
        st.plotly_chart(px.box(work,x='BUILDINGID',y='rata_rata_rssi',title='RSSI berdasarkan Gedung',labels={'rata_rata_rssi':'RSSI rata-rata (dBm)'},template='plotly_white'),use_container_width=True)
    if 'FLOOR' in work:
        st.plotly_chart(px.box(work,x='FLOOR',y='rata_rata_rssi',title='RSSI berdasarkan Lantai',labels={'rata_rata_rssi':'RSSI rata-rata (dBm)'},template='plotly_white'),use_container_width=True)
with tab3:
    st.subheader('Ringkasan')
    st.dataframe(pd.DataFrame({'Statistik':['Mean RSSI','Median RSSI','Standar deviasi','Minimum','Maksimum','Baris tanpa AP'],'Nilai':[valid.mean(),valid.median(),valid.std(),valid.min(),valid.max(),int((count==0).sum())]}),hide_index=True)
    st.caption('Dashboard ini hanya mendukung analisis RSSI dan deteksi access point. Dataset tidak menyediakan throughput, latency, atau packet loss.')

