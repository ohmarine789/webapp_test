# %%
import streamlit as st
import pandas as pd
import numpy as np

# -------------------------
# 페이지 설정
# -------------------------
st.set_page_config(
    page_title="Streamlit 공부 앱",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Streamlit 기능 공부 앱")

st.write("😭여러가지 Streamlit 기능을 테스트해볼 수 있는 앱입니다.")

# -------------------------
# 사이드바
# -------------------------
st.sidebar.header("⚙️ 설정")

name = st.sidebar.text_input("이름을 입력하세요", "방문자")

rows = st.sidebar.slider(
    "데이터 행 개수 선택",
    10, 200, 50
)

chart_type = st.sidebar.selectbox(
    "차트 종류 선택",
    ["Line Chart", "Bar Chart", "Area Chart"]
)

show_table = st.sidebar.checkbox("데이터 테이블 보기", True)

# -------------------------
# 인사
# -------------------------
st.subheader(f"안녕하세요 {name}님 👋")

# -------------------------
# 데이터 생성
# -------------------------
data = pd.DataFrame(
    np.random.randn(rows, 3),
    columns=["A", "B", "C"]
)

# -------------------------
# 차트 출력
# -------------------------
st.subheader("📊 차트")

if chart_type == "Line Chart":
    st.line_chart(data)

elif chart_type == "Bar Chart":
    st.bar_chart(data)

else:
    st.area_chart(data)

# -------------------------
# 데이터 테이블
# -------------------------
if show_table:
    st.subheader("📋 데이터 테이블")
    st.dataframe(data)

# -------------------------
# 통계 정보
# -------------------------
st.subheader("📈 통계 요약")

if st.button("통계 보기"):
    st.write(data.describe())

# -------------------------
# 컬럼 선택
# -------------------------
st.subheader("🔎 컬럼 선택")

column = st.selectbox(
    "보고 싶은 컬럼 선택",
    data.columns
)

st.line_chart(data[column])

# -------------------------
# 파일 업로드
# -------------------------
st.subheader("📂 CSV 파일 업로드")

uploaded_file = st.file_uploader(
    "CSV 파일을 업로드하세요",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.write("업로드된 데이터")
    st.dataframe(df)

    st.write("기본 통계")
    st.write(df.describe())

# -------------------------
# 진행률 표시
# -------------------------
st.subheader("⏳ 진행률 테스트")

progress = st.progress(0)

if st.button("작업 시작"):
    for i in range(100):
        progress.progress(i + 1)

st.success("앱 실행 완료!")