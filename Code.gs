function doGet() {
  return HtmlService.createHtmlOutputFromFile('index')
      .setTitle('노래방 설치 블로그 작성기')
      .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

// 블로그 포스팅 초안 생성 함수
function generateBlogPost(data) {
  var location = data.location;
  var model = data.model;
  var highlights = data.highlights;

  var content = "## [" + location + "] 드디어 집에도 노래방 완성! " + model + " 설치 후기\n\n" +
                "안녕하세요! 노래방 기기 설치 전문팀입니다. 😊\n" +
                "오늘은 " + location + "에 완벽한 노래방 환경을 세팅해 드리고 왔습니다!\n\n" +
                "이번에 설치해 드린 기기는 바로 **" + model + "** 모델인데요, 생생한 설치 현장을 소개해 드립니다.\n\n" +
                "### 🔍 1. 설치 전 (Before) 현장 모습\n" +
                "[설치 전 사진을 여기에 첨부해주세요]\n\n" +
                "평범했던 공간이 어떻게 변신할지 기대가 되는 순간이었었습니다. 꼼꼼하게 사전 점검을 진행했습니다.\n\n" +
                "### 🛠️ 2. 꼼꼼한 설치 및 시공 과정\n" +
                "- 특징 및 강조점: " + (highlights ? highlights : "깔끔한 배선 정리와 완벽한 음향 세팅") + "\n" +
                "소음과 진동까지 고려하여 안전하게 시공해 드렸습니다.\n\n" +
                "### ✨ 3. 설치 후 (After) 감동의 비포 & 애프터!\n" +
                "[설치 후 사진을 여기에 첨부해주세요]\n\n" +
                "화려한 미러볼 조명과 웅장한 사운드가 더해져 언제든 신나게 노래를 즐기실 수 있게 되었습니다!\n\n" +
                "--- \n" +
                "**📞 노래방 기기 설치 문의**\n" +
                "가정용, 상업용, 펜션 설치 문의 환영합니다! [연락처 입력]\n\n" +
                "#노래방설치 #가정용노래방 #" + location.replace(/ /g, '') + " #홈노래방 #" + model.replace(/ /g, '') + " #노래방기기 #설치후기";

  return content;
}
