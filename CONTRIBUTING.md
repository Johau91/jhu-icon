# Contributing · 참여 방법

**English** · [한국어](#한국어)

## Ask for an icon or a fix

[Search first](https://icon.jhu.kr/), then open an [icon request](https://github.com/Johau91/jhu-icon/issues/new?template=icon-request.yml) or an [icon fix](https://github.com/Johau91/jhu-icon/issues/new?template=icon-fix.yml).

## Send an icon

1. Draw a line version and a filled version on a 24 × 24 canvas.
2. Line icons use a 1.75 stroke with round caps and joins. Filled icons use shapes only.
3. Use `currentColor` as the only color.
4. Save both with the same lowercase name, such as `line/mail-box.svg` and `filled/mail-box.svg`.
5. Run `python3 scripts/check_icons.py`, update the icon counts in both READMEs, then open a pull request.

Only send your own drawings. Do not trace or convert icons from another set. Contributions are released under the [MIT license](LICENSE).

The website and this repository share one icon source, so an accepted icon is also added to icon.jhu.kr.

## 한국어

**요청하기** · [먼저 검색해 보고](https://icon.jhu.kr/) 없으면 [새 아이콘 요청](https://github.com/Johau91/jhu-icon/issues/new?template=icon-request.yml)이나 [수정 제안](https://github.com/Johau91/jhu-icon/issues/new?template=icon-fix.yml)을 남겨 주세요.

**직접 그려 보내기**

1. 24 × 24 크기로 선형과 채움형을 하나씩 그려요.
2. 선형은 선 두께 1.75에 끝과 모서리를 둥글게, 채움형은 면으로만 그려요.
3. 색은 `currentColor`만 써요.
4. `line/mail-box.svg`, `filled/mail-box.svg`처럼 같은 영어 소문자 이름으로 저장해요.
5. `python3 scripts/check_icons.py`로 확인하고, 두 안내문의 아이콘 수를 고친 뒤 풀 리퀘스트를 보내 주세요.

직접 그린 그림만 받아요. 다른 아이콘 세트를 따라 그리거나 변환한 파일은 받을 수 없어요. 보내 주신 아이콘은 [MIT 라이선스](LICENSE)로 공개되고 icon.jhu.kr에도 함께 올라가요.
