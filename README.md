# [jhu.icon](https://icon.jhu.kr/)

[![jhu.icon 무료 SVG 아이콘 2,551종 · 2,551 free SVG icons](images/hero.png)](https://icon.jhu.kr/)

**홍보 영상 · Promo video**

https://github.com/user-attachments/assets/b9bdecd5-a14d-4c40-ba96-df5c582a6146

한글과 영어로 검색하는 무료 아이콘 2,551종입니다. 선형과 채움형을 합쳐 SVG 5,102개를 제공합니다.

Search 2,551 free icons in Korean or English. Use 5,102 SVGs in line and filled styles, or call the public API and read-only MCP server.

- [아이콘 검색과 편집 · Browse icons](https://icon.jhu.kr/)
- [전체 SVG 받기 · Download ZIP](https://icon.jhu.kr/icons.zip)
- [움직이는 아이콘 100종 · Animated icons](https://icon.jhu.kr/animated-icons/)
- [API 문서 · API reference](https://icon.jhu.kr/icon-api/)
- [AI에 연결하기 · MCP setup](https://icon.jhu.kr/icon-api/#mcp)

## 미리보기 · Preview

63개 분류에서 고른 아이콘입니다. 회색은 선형, 파란색은 채움형이에요. A sample from all 63 categories: gray is line, blue is filled.

![63개 분류별 아이콘 미리보기 · Icons by category](images/categories.png)

<details>
<summary>선형 2,551종 모두 보기 · All line icons</summary>

![선형 아이콘 전체 · All 2,551 line icons](images/all-line.png)

</details>

<details>
<summary>채움형 2,551종 모두 보기 · All filled icons</summary>

![채움형 아이콘 전체 · All 2,551 filled icons](images/all-filled.png)

</details>

## 최근 업데이트 · What's new

**2026-12-23**

- 음악 아이콘 42종을 무료로 추가했어요. 악기, 스튜디오, 플레이어, 음반·공연 분류가 각각 12종이 됐어요.
- Added 42 music icons under MIT. Instruments, studio, player, and records and shows now have 12 icons each.
- [음악 아이콘 48종 모아보기 · See all 48 music icons](https://icon.jhu.kr/music-icons/)

**2026-12-22**

- 아이콘 102종을 더 알아보기 쉽게 다시 그렸어요. 아래는 그중 두 번째로 다듬은 43종의 전후 비교입니다.
- Redrew 102 icons for clarity. The image shows the latest 43, before in gray and after in blue.

![다시 그린 아이콘 43종 전후 비교 · Before and after of 43 redrawn icons](images/before-after-2026-12-22.png)

**2026-12-21**

- 카페, 세탁, 사진, 자동차, 뷰티, 농업, 철도, 육아, 영화, 치과 아이콘 500종을 추가했어요.
- 새 파일, 새 폴더, 와이파이 끊김, 확대와 축소 등 화면 동작 아이콘 9종을 추가했어요.
- Added 500 icons across 10 new categories and 9 interface action icons.

## SVG 파일 · SVG files

| 폴더 · Folder | 내용 · Contents |
| --- | --- |
| [`line/`](line) | 선형 SVG 2,551개 · 2,551 line icons |
| [`filled/`](filled) | 채움형 SVG 2,551개 · 2,551 filled icons |

모두 24×24 크기이고 색은 `currentColor`를 따릅니다. 파일 이름은 두 폴더가 같아요. Every icon is 24×24, uses `currentColor`, and has the same file name in both folders.

## API

키 없이 아이콘을 검색하거나 SVG를 불러올 수 있어요. No API key required.

```sh
curl -G 'https://icon.jhu.kr/api/v1/icons' --data-urlencode 'q=기도손' --data-urlencode 'limit=3'
curl 'https://icon.jhu.kr/api/v1/icons/home.svg?style=line&size=32&stroke=2'
```

```html
<img src="https://icon.jhu.kr/api/v1/icons/home.svg?style=filled&size=24" width="24" height="24" alt="홈">
```

## MCP

원격 MCP 서버를 지원하는 AI 앱에 `https://icon.jhu.kr/mcp`를 **Streamable HTTP**로 연결하세요. 아래는 `mcpServers` 설정을 지원하는 앱의 예시입니다.

```json
{
  "mcpServers": {
    "jhu-icon": {
      "type": "http",
      "url": "https://icon.jhu.kr/mcp"
    }
  }
}
```

- `search_icons` 검색 · Find icons by Korean or English keyword, e.g. `{"query":"홈","limit":5}`.
- `get_icon` SVG 가져오기 · Get SVG code, a URL and license details, e.g. `{"name":"home","style":"line","size":24,"stroke":2}`.

예시 요청 · “jhu.icon에서 장바구니 아이콘을 찾아 32px 선형 SVG로 가져와 줘.”

## License

무료 아이콘과 이 저장소의 자료는 [MIT](LICENSE)로 제공합니다. 복사본이나 주요 부분을 배포할 때 저작권과 허가문을 포함해 주세요. 사이트에 [jhu.icon](https://icon.jhu.kr/) 링크를 표시하는 것은 선택입니다. 올인원 전용 움직이는 아이콘 400종은 이 저장소에 없고 무료 라이선스에 포함되지 않습니다.

The free icons and files here are MIT licensed. Keep the copyright and permission notice with copies or substantial portions. A visible credit link is optional. The 400 animations exclusive to the All-in-One bundle are not in this repository and are not covered by this license.
