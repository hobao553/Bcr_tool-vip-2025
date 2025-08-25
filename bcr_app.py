import random
import streamlit as st

def predict_next(results):
    if not results:
        return random.choice(["B", "P"])

    last3 = results[-3:]

    if len(set(last3)) == 1:
        return last3[-1]

    if len(last3) == 3 and last3[0] != last3[1] and last3[1] != last3[2]:
        return "B" if last3[-1] == "P" else "P"

    return random.choice(["B", "P"])

st.title("🎲 Baccarat Predictor (Demo)")
st.write("Nhập kết quả trước: **B** = Banker, **P** = Player")

user_input = st.text_input("Nhập chuỗi (vd: B P B P B):").upper().split()

if st.button("Dự đoán"):
    prediction = predict_next(user_input)
    st.success(f"👉 Dự đoán ván tiếp theo: **{prediction}**")
