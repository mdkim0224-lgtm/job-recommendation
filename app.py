import streamlit as st
import pandas as pd
import os
from supabase import create_client, Client

# 🔹 Supabase 연결 (환경 변수에서 불러오기)
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

st.title("공공일자리 취업 연계 추천 시스템")

# 🔹 드롭다운 메뉴
age_group = st.selectbox("연령대를 선택하세요", ["20대", "30대", "40대", "50대", "60대 이상"])
gender = st.selectbox("성별을 선택하세요", ["남", "여"])

if st.button("추천받기"):
    # 🔹 Supabase에서 조건에 맞는 데이터 불러오기
    response = supabase.table("job_data").select("*")\
        .eq("참여자_연령대", age_group).eq("참여자_성별", gender).execute()
    
    data = response.data

    if not data:
        st.warning("해당조건에 맞는 사업정보가 없습니다. 다른 조건을 선택해주세요.")
    else:
        df = pd.DataFrame(data)

        # 🔹 사업명별 취업연계율 계산
        grouped = df.groupby("사업명")["취업_연계_여부"].mean().reset_index()
        best_row = grouped.loc[grouped["취업_연계_여부"].idxmax()]

        st.success(f"추천 사업: {best_row['사업명']} "
                   f"(취업 연계율: {best_row['취업_연계_여부']:.2%})")
