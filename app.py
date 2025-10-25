import streamlit as st
import pandas as pd
import io

# =====================
# タイトルと説明
# =====================
st.title("社内試算表デモアプリ")
st.write("試算表をアップロードすると、着地予測・納税額・節税提案を表示します。")

# =====================
# ファイルアップロード
# =====================
uploaded_file = st.file_uploader(
    "試算表をアップロードしてください（CSVまたはExcel）",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    # =====================
    # CSVかExcelかで読み込みを分ける
    # =====================
    if uploaded_file.name.endswith(".csv"):
        try:
            # UTF-8で読み込み
            df = pd.read_csv(io.BytesIO(uploaded_file.getvalue()))
        except UnicodeDecodeError:
            # UTF-8で失敗した場合はShift-JISで読み込み
            df = pd.read_csv(io.BytesIO(uploaded_file.getvalue()), encoding="shift_jis")
    else:
        df = pd.read_excel(uploaded_file)

    # =====================
    # アップロードデータ表示
    # =====================
    st.subheader("アップロードデータ")
    st.dataframe(df)

    # =====================
    # 着地予測（簡易：数値列の平均）
    # =====================
    st.subheader("着地予測（簡易計算）")
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    prediction = {col: df[col].mean() for col in numeric_cols}
    st.write(prediction)

    # =====================
    # 納税額計算（税率30%で簡易計算）
    # =====================
    st.subheader("納税額（簡易計算）")
    tax_rate = 0.3
    tax_amount = {col: round(val * tax_rate, 0) for col, val in prediction.items()}
    st.write(tax_amount)

    # =====================
    # 節税提案（簡易：税額を5%削減できると仮定）
    # =====================
    st.subheader("節税提案（簡易）")
    tax_saving_rate = 0.05
    tax_saving = {col: round(val * tax_saving_rate, 0) for col, val in tax_amount.items()}
    suggested_tax = {col: val - tax_saving[col] for col, val in tax_amount.items()}

    st.write("節税可能額:", tax_saving)
    st.write("節税後の納税額（提案）:", suggested_tax)

