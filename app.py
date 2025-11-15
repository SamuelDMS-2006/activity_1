import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ============================
# CARGA DE DATOS
# ============================
@st.cache_data
def load_data():
    return pd.read_csv("university_student_data.csv")

df = load_data()

# ============================
# TÍTULO
# ============================
st.title("University Data Dashboard")
st.write("Panel interactivo para analizar admisiones, inscripción, retención y satisfacción estudiantil.")

# ============================
# FILTROS
# ============================
st.sidebar.header("Filtros")

years = st.sidebar.multiselect(
    "Año",
    sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

terms = st.sidebar.multiselect(
    "Término",
    df["Term"].unique(),
    default=df["Term"].unique()
)

departments = [
    "Engineering Enrolled",
    "Business Enrolled",
    "Arts Enrolled",
    "Science Enrolled"
]

selected_depts = st.sidebar.multiselect(
    "Departamentos",
    departments,
    default=departments
)

# Aplicar filtros
filtered_df = df[
    (df["Year"].isin(years)) &
    (df["Term"].isin(terms))
]

# ============================
# KPIs
# ============================
st.subheader("Indicadores principales")

col1, col2, col3 = st.columns(3)

col1.metric("Retención promedio (%)", round(filtered_df["Retention Rate (%)"].mean(), 2))
col2.metric("Satisfacción promedio (%)", round(filtered_df["Student Satisfaction (%)"].mean(), 2))
col3.metric("Total inscritos", int(filtered_df["Enrolled"].sum()))

# ============================
# GRÁFICO: RETENCIÓN
# ============================
st.subheader("Retención por año")

fig, ax = plt.subplots()
data = filtered_df.groupby("Year")["Retention Rate (%)"].mean()
ax.plot(data.index, data.values)
ax.set_xlabel("Año")
ax.set_ylabel("Retención (%)")
st.pyplot(fig)

# ============================
# GRÁFICO: SATISFACCIÓN
# ============================
st.subheader("Satisfacción estudiantil por año")

fig, ax = plt.subplots()
data = filtered_df.groupby("Year")["Student Satisfaction (%)"].mean()
ax.plot(data.index, data.values)
ax.set_xlabel("Año")
ax.set_ylabel("Satisfacción (%)")
st.pyplot(fig)

# ============================
# GRÁFICO: PRIMAVERA vs OTOÑO
# ============================
st.subheader("Inscritos por término")

fig, ax = plt.subplots()
term_data = filtered_df.groupby("Term")["Enrolled"].mean()
ax.bar(term_data.index, term_data.values)
ax.set_xlabel("Término")
ax.set_ylabel("Inscritos")
st.pyplot(fig)

# ============================
# GRÁFICO: DEPARTAMENTOS
# ============================
st.subheader("Inscripción por departamento a lo largo del tiempo")

fig, ax = plt.subplots()

for dept in selected_depts:
    dept_data = filtered_df.groupby("Year")[dept].mean()
    ax.plot(dept_data.index, dept_data.values, label=dept.replace(" Enrolled", ""))

ax.set_xlabel("Año")
ax.set_ylabel("Inscritos")
ax.legend()
st.pyplot(fig)
