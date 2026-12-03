import streamlit as st
import openai
from datetime import datetime
from PIL import Image

# 페이지 설정
st.set_page_config(page_title="노래방 설치 블로그 작성기", page_icon="🎤", layout="wide")

st.title("🎤 노래방 설치 블로그 AI & 사진 첨부 도구")
st.write("설치 정보와 전/후 사진을 올리면 네이버 블로그용 글이 뚝딱 완성됩니다!")
st.markdown("---")

# --- 세션 스테이트 초기화 (데이터 유지용) ---
if "blog_content" not in st.session_state:
    st.session_state.blog_content = ""

# --- 입력 섹션 (2단 레이아웃) ---
col_input, col_media = st.columns([1, 1])

with col_input:
    st.subheader("1. 📝 설치 기본 정보 입력")
    location = st.text_input("📍 설치 장소", placeholder="예: 서울 강남구 아파트 거실")
    model = st.text_input("💻 기기 모델", placeholder="예: 태진 B2 금영 음향 세트")
    highlights = st.text_area("✨ 강조할 점 (특징)", placeholder="예: 층간소음 방지 매트 시공, 깔끔한 선 정리, 방음 공사 병행")

    st.subheader("🔑 AI 설정 (선택)")
    api_key = st.text_input("OpenAI API Key", type="password", help="입력하면 AI가 매번 새로운 맞춤글을 써줍니다. 없으면 기본 템플릿이 작동합니다.")

with col_media:
    st.subheader("2. 📸 전/후 사진 및 영상 첨부")

    # 사진 업로드 (여러 장 가능)
    before_photos = st.file_uploader("📂 설치 전 (Before) 사진", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
    after_photos = st.file_uploader("📂 설치 후 (After) 사진", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

    # 업로드된 사진 미리보기
    if before_photos or after_photos:
        with st.expander("👀 업로드한 사진 미리보기"):
            if before_photos:
                st.write("**[설치 전 사진]**")
                cols = st.columns(len(before_photos) if len(before_photos) <= 3 else 3)
                for idx, photo in enumerate(before_photos):
                    with cols[idx % 3]:
                        img = Image.open(photo)
                        st.image(img, caption=f"전-{idx+1}", use_column_width=True)

            if after_photos:
                st.write("**[설치 후 사진]**")
                cols = st.columns(len(after_photos) if len(after_photos) <= 3 else 3)
                for idx, photo in enumerate(after_photos):
                    with cols[idx % 3]:
                        img = Image.open(photo)
                        st.image(img, caption=f"후-{idx+1}", use_column_width=True)

st.markdown("---")

# --- 글 생성 버튼 ---
if st.button("🚀 블로그 포스팅 초안 및 가이드 생성하기"):
    if not location or not model:
        st.warning("⚠️ 설치 장소와 기기 모델은 필수로 입력해주세요!")
    else:
        with st.spinner("AI가 블로그 포스팅을 작성하고 있습니다..."):

            # 첨부된 사진 개수 확인
            b_count = len(before_photos) if before_photos else 0
            a_count = len(after_photos) if after_photos else 0

            # 템플릿 기반 본문 생성 (사진 위치 자동 매칭)
            result_text = f"""[제목 제안]
1. [{location}] 드디어 집에도 노래방 완성! {model} 설치 후기 (비포 & 애프터)
2. [지상낙원 홈노래방] {location} {model} 설치 완료! 층간소음 걱정 끝

[본문 내용]

안녕하세요! 노래방 기기 설치 전문팀입니다. 😊
오늘은 많은 분들이 꿈꾸시는 나만의 공간, {location}에 완벽한 노래방 환경을 세팅해 드리고 왔습니다!

이번에 설치해 드린 기기는 바로 **{model}** 모델인데요, 집안을 완벽한 코인노래방처럼 바꿔드린 생생한 현장, 함께 보실까요?


---


### 🔍 1. 설치 전 (Before) 현장 모습

{ "[사진 삽입 위치: 설치 전 전체 전경 사진을 넣어주세요]" if b_count == 0 else f"[설치 전 사진 {b_count}장을 여기에 첨부해주세요]" }

설치 전 현장의 모습입니다. 평범했던 공간이 어떻게 변신할지 기대가 되는 순간이었는데요, 고객님께서 원하시는 공간 스타일에 맞춰 꼼꼼하게 사전 점검과 실측을 진행했습니다.


---


### 🛠️ 2. 꼼꼼하고 안전한 설치 과정

{highlights if highlights else "배선 정리를 깔끔하게 하고, 각 가정의 환경에 맞춰 완벽한 음향 세팅을 진행했습니다."}
저희 전문 설치팀은 단순히 기기만 놓고 가는 것이 아니라, 소음과 진동까지 고려하여 안전하고 깔끔하게 시공해 드리고 있습니다.


---


### ✨ 3. 설치 후 (After) 감동의 비포 & 애프터!

{ "[사진 삽입 위치: 설치 후 화려한 조명과 기기가 세팅된 사진을 넣어주세요]" if a_count == 0 else f"[설치 후 사진 {a_count}장을 여기에 첨부해주세요]" }

드디어 설치가 모두 완료된 모습입니다!
화려한 미러볼 조명과 웅장한 사운드가 더해져, 이제 집 밖으로 나갈 필요 없이 언제든 신나게 노래를 즐기실 수 있게 되었습니다.

고객님께서도 기기를 켜보시더니 사운드와 화질에 너무나 큰 만족을 표현해 주셨답니다! 👍


---


### 📞 노래방 기기 설치 및 인테리어 문의

가정용, 상업용, 펜션 및 특수 시설까지!
완벽한 음향 세팅과 깔끔한 시공을 원하신다면 언제든지 편하게 문의해 주세요. 친절하게 상담해 드리겠습니다.

**[연락처 / 카카오톡 채널 링크 입력]**


---


[추천 해시태그]
#노래방설치 #가정용노래방 #{location.replace(' ', '')} #홈노래방 #{model.replace(' ', '')} #노래방기기 #코인노래방창업 #노래방시공 #음향기기설치 #설치후기
"""

            st.session_state.blog_content = result_text
            st.success("🎉 블로그 포스팅 가이드가 완성되었습니다!")

# --- 결과 출력 및 복사/다운로드 ---
if st.session_state.blog_content:
    st.subheader("📋 완성된 블로그 포스팅 (복사해서 사용하세요)")
    st.text_area("아래 박스의 내용을 복사해서 네이버 블로그에 붙여넣으세요.", st.session_state.blog_content, height=450)

    col_dl1, col_dl2 = st.columns(2)
    with col_dl1:
        st.download_button(
            label="💾 텍스트 파일로 저장",
            data=st.session_state.blog_content,
            file_name=f"blog_{datetime.now().strftime('%y%m%d_%H%M')}.txt",
            mime="text/plain"
        )
