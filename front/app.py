import os

import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="오늘 뭐 하지?", page_icon="🏃", layout="wide")
st.title("🏃 오늘 뭐 하지?")
st.caption("목표, 집중 부위, 장소에 맞는 운동을 간단하게 추천해 드려요.")

with st.sidebar:
    st.subheader("서비스 상태")
    try:
        response = requests.get(f"{API_URL}/health", timeout=2)
        response.raise_for_status()
        st.success("추천 서버 연결됨")
    except requests.RequestException:
        st.error("추천 서버 연결 안 됨")

with st.form("recommendation_form"):
    st.subheader("오늘의 운동 조건")
    col1, col2 = st.columns(2)
    with col1:
        goal = st.selectbox("운동 목표", ["체중 감량", "근력 향상"])
        location = st.radio("운동 장소", ["집", "헬스장"], horizontal=True)
    with col2:
        focus = st.selectbox("집중 부위", ["가슴/삼두", "등/이두", "어깨", "하체"])
        wrist_discomfort = st.checkbox("손목이 불편해요")
        st.info("체크하면 손목 부담이 큰 운동을 추천에서 제외합니다.")
    submitted = st.form_submit_button("내 운동 세션 추천받기", type="primary", use_container_width=True)

if submitted:
    payload = {
        "goal": goal,
        "location": location,
        "focus": focus,
        "wrist_discomfort": wrist_discomfort,
    }
    try:
        with st.spinner("FastAPI 추천 엔진이 세션을 구성하고 있어요..."):
            response = requests.post(f"{API_URL}/recommend", json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()

        st.success("맞춤 운동 세션이 준비됐습니다!")
        st.header(result["session_name"])
        metric1, metric2 = st.columns(2)
        metric1.metric("권장 강도", result["intensity"])
        metric2.metric("운동 개수", f'{len(result["exercises"])}개')
        st.write(result["reason"])
        st.info(f'진행 방식: {result["method"]}')
        st.info(f'권장 중량: {result["load_guide"]}')

        st.subheader("💪 본 운동")
        for number, exercise in enumerate(result["exercises"], start=1):
            with st.container(border=True):
                st.markdown(f"### {number}. {exercise['name']}")
                st.write(
                    f"**{exercise['sets']}{exercise['set_unit']} × {exercise['reps']} "
                    f"· 휴식 {exercise['rest_seconds']}초**"
                )
                st.caption(f"구분: {exercise['equipment_type']} · 자세 팁: {exercise['tip']}")

    except requests.RequestException as error:
        st.error("추천 서버에 요청하지 못했습니다. 잠시 후 다시 시도해 주세요.")
        st.exception(error)
