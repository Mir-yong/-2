import streamlit as st
import pandas as pd
import plotly.graph_objects as ui_3d
# 핵심 포인트: 백엔드 폴더(src)의 models 파일에서 알고리즘 함수를 수입해옵니다!
from src.models import run_loading_algorithm

st.set_page_config(page_title="3D 적재 시뮬레이터", layout="wide")
st.title("🚀 [버전2] 3D 컨테이너 적재 최적화 시뮬레이터 🚀")
st.subheader("모듈화 디자인 패턴 적용 프로토타입")

# 백엔드 엔진 가동하여 결과 데이터 수신
container_result = run_loading_algorithm()

left_col, right_col = st.columns([1, 1.2])

with left_col:
    st.markdown("### 📋 실제 적재 좌표 결과")
    packed_data = []
    for box in container_result.loaded_items:
        packed_data.append({
            "화물 ID": box.item_id,
            "목적지": f"Dest {box.destination}",
            "무게 (kg)": box.weight,
            "X 좌표": box.x, "Y 좌표": box.y, "Z 좌표": box.z
        })
    st.dataframe(pd.DataFrame(packed_data), use_container_width=True)

with right_col:
    st.markdown("### 🧊 3D 컨테이너 가상 적재 레이아웃")
    fig = ui_3d.Figure()
    for box in container_result.loaded_items:
        fig.add_trace(ui_3d.Mesh3d(
            x=[box.x, box.x+box.length, box.x+box.length, box.x, box.x, box.x+box.length, box.x+box.length, box.x],
            y=[box.y, box.y, box.y+box.width, box.y+box.width, box.y, box.y, box.y+box.width, box.y+box.width],
            z=[box.z, box.z, box.z, box.z, box.z+box.height, box.z+box.height, box.z+box.height, box.z+box.height],
            i=[7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2], j=[3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3], k=[0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 2, 7],
            opacity=0.7, color=box.color, name=box.item_id,
            text=f"ID: {box.item_id}<br>무게: {box.weight}kg", hoverinfo="text"
        ))
    fig.update_layout(
        scene=dict(
            xaxis=dict(title='X', range=[0, container_result.length]),
            yaxis=dict(title='Y', range=[0, container_result.width]),
            zaxis=dict(title='Z', range=[0, container_result.height]),
            aspectmode='manual', aspectratio=dict(x=2, y=1, z=1)
        ),
        margin=dict(r=0, l=0, b=0, t=0), height=500
    )
    st.plotly_chart(fig, use_container_width=True)