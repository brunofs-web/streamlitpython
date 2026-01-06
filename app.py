import streamlit as st

# Título do app
st.title("Calculadora de Juros Compostos")

# Entradas do usuário
capital = st.number_input("Capital inicial (R$)", min_value=0.0, value=1000.0, step=100.0)
taxa = st.number_input("Taxa de juros (% ao ano)", min_value=0.0, value=5.0, step=0.1)
tempo = st.number_input("Tempo (quantidade de anos)", min_value=0, value=12, step=1)

# Botão para calcular
if st.button("Calcular"):
    taxa_decimal = taxa / 100
    montante = capital * (1 + taxa_decimal) ** tempo
    juros = montante - capital

    st.success("Resultado do cálculo:")
    st.write(f"📌 **Montante final:** R$ {montante:,.2f}")
    st.write(f"📈 **Juros ganhos:** R$ {juros:,.2f}")



