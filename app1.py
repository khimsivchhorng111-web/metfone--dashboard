
import streamlit as st
import pandas as pd
import plotly.express as px
import random

# កំណត់ទម្រង់ទំព័រ Web Dashboard
st.set_page_config(page_title="Phnom Penh Internet Dashboard", layout="wide")
st.title("📊 Phnom Penh Internet Network Usage Analysis")
st.subheader("ទិន្នន័យវិភាគការប្រើប្រាស់បណ្តាញអ៊ីនធឺណិតនៅភ្នំពេញ (Educational Project)")
st.markdown("---")

# បង្កើតទិន្នន័យគំរូ
@st.cache_data
def generate_data():
    districts = ['Chamkar Mon', 'Daun Penh', 'Prampir Meakkara', 'Tuol Kork', 'Dangkao', 'Meanchey', 'Sen Sok', 'Pur Senchey']
    network_types = ['4G', '5G']
    data = []
    for i in range(100):
        district = random.choice(districts)
        network = random.choice(network_types)
        traffic = round(random.uniform(80, 150), 2) if district in ['Chamkar Mon', 'Tuol Kork'] else round(random.uniform(30, 85), 2)
        avg_speed = round(random.uniform(35, 60), 2) if district in ['Chamkar Mon', 'Tuol Kork'] else round(random.uniform(15, 35), 2)
        data.append([district, network, traffic, avg_speed])
    return pd.DataFrame(data, columns=['District', 'Network_Type', 'Total_Traffic_TB_Daily', 'Avg_Download_Speed_Mbps'])

df = generate_data()

# បង្ហាញលេខគន្លឹះសំខាន់ៗ (Metrics)
col1, col2 = st.columns(2)
with col1:
    st.metric("📊 សរុបការប្រើប្រាស់ទិន្នន័យ (Total Traffic)", f"{round(df['Total_Traffic_TB_Daily'].sum(), 2)} TB")
with col2:
    st.metric("⚡ ល្បឿនទាញយកមធ្យម (Avg Speed)", f"{round(df['Avg_Download_Speed_Mbps'].mean(), 2)} Mbps")

st.markdown("---")
st.write("### 📈 បរិមាណ Traffic សរុបតាមខណ្ឌ (Daily Traffic by District)")
fig_traffic = px.bar(df, x='District', y='Total_Traffic_TB_Daily', color='Network_Type', barmode='group', template="plotly_dark")
st.plotly_chart(fig_traffic, use_container_width=True)

st.write("### 📋 ទិន្នន័យលម្អិត")
st.dataframe(df, use_container_width=True)

# បន្ថែម Disclaimer ការពារការប្រើប្រាស់ឈ្មោះក្រុមហ៊ុន
st.markdown("---")
st.caption("⚠️ **Disclaimer:** This website is a student educational project for learning data analysis. All data shown here is mock data and does not represent the actual data of any company.")
