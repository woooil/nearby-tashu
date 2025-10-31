# 내 근처 타슈 단축어

대전광역시 공영자전거 [타슈](https://www.tashu.or.kr)의 위치를 사용자 근처에서 찾아 알려주는 Apple Shortcut입니다.

---

## 준비 사항
* [타슈 Open API](https://www.tashu.or.kr/noticeDetail.do?seq=28): 타슈 대여소 현황을 호출하는 데 필요합니다.
* [Pythonista](https://apps.apple.com/kr/app/pythonista-3/id1085978097): Python을 실행하는 데 필요합니다.

---

## 사용 방법
1. Pythonista에서 `nearby_tashu.py`를 불러옵니다.
1. [이곳](https://www.icloud.com/shortcuts/3f98b1b5546a4830b81d62616a428ff6)에서 단축어를 다운받거나 프로젝트 파일에서 `내 근처 타슈 (Shared).shortcut`를 다운받아 Shortcuts 앱에 불러옵니다.
1. 타슈 API Key를 단축어 입력 값에 주입합니다.
1. 단축어의 Pythonista 블록에서 스크립트 파일을 `nearby_tashu.py`로 지정합니다.
1. 단축어를 실행하면 근처 타슈 정거장마다 주차된 타슈의 개수를 알림으로 확인할 수 있습니다.