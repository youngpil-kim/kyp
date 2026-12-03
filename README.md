# 🎤 노래방 설치 블로그 AI 자동 작성기 (Karaoke Blog AI Maker)

노래방 설치 현장(가정용, 상업용, 펜션 등)의 정보와 전/후 사진을 입력하면, 네이버 블로그 검색 엔진 최적화(SEO)에 맞춘 홍보 포스팅 초안과 사진 배치 가이드를 자동으로 생성해 주는 Streamlit 웹 애플리케이션입니다.

---

## 🛠️ 주요 기능
- **설치 정보 입력:** 장소, 기기 모델, 강조할 점(특징) 입력
- **사진 업로드 및 미리보기:** 설치 전(Before) / 설치 후(After) 사진을 여러 장 업로드하고 썸네일로 미리 확인
- **자동 블로그 템플릿 생성:** 네이버 블로그에 최적화된 본문 구성 및 해시태그 자동 생성
- **간편 복사 및 다운로드:** 버튼 하나로 텍스트 복사 또는 `.txt` 파일 다운로드

---

## 💻 로컬 실행 방법 (VS Code)

1. 이 저장소를 클론하거나 다운로드합니다.
2. 터미널을 열고 필요한 라이브러리를 설치합니다:
   ```bash
   pip install -r requirements.txt
   ```
3. 스트림릿 앱을 실행합니다:
   ```bash
   streamlit run blog_tool.py
   ```

---

## ☁️ 스마트폰에서 사용하기 (Streamlit Community Cloud 배포)

이 앱을 GitHub에 업로드하면, 스마트폰 웹브라우저에서 언제 어디서나 접속해 사용할 수 있습니다.

1. 본인의 **GitHub 계정**에 새 Public Repository(예: `karaoke-blog-maker`)를 만듭니다.
2. `blog_tool.py`, `requirements.txt`, `.gitignore` 파일을 업로드합니다.
3. [Streamlit Community Cloud](https://share.streamlit.io/)에 접속하여 로그인합니다.
4. **[New app]**을 누르고 방금 만든 깃허브 저장소를 선택한 뒤 **[Deploy]**를 누릅니다.
5. 생성된 웹 주소를 스마트폰 브라우저로 접속하여 홈 화면에 추가하면 앱처럼 편리하게 사용할 수 있습니다!
