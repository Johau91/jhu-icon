# [jhu.icon](https://icon.jhu.kr/)

한글과 영어로 검색하는 무료 아이콘 1,000종입니다. 선형과 채움형을 합쳐 SVG 2,000개를 제공합니다.

Search 1,000 free icons in Korean or English. Download 2,000 SVGs in line and filled styles, or use the public API and read-only MCP server.

- [아이콘 검색과 편집 · Browse icons](https://icon.jhu.kr/)
- [전체 SVG 받기 · Download ZIP](https://icon.jhu.kr/icons.zip)
- [API 문서 · API reference](https://icon.jhu.kr/icon-api/)
- [AI에 연결하기 · MCP setup](https://icon.jhu.kr/icon-api/#mcp)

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

무료 아이콘과 이 저장소의 자료는 [MIT](LICENSE)로 제공합니다. 복사본이나 주요 부분을 배포할 때 저작권과 허가문을 포함해 주세요. 사이트에 [jhu.icon](https://icon.jhu.kr/) 링크를 표시하는 것은 선택입니다. 유료 팩의 미리보기는 무료 라이선스에 포함되지 않습니다.

The free icons and files here are MIT licensed. Keep the copyright and permission notice with copies or substantial portions. A visible credit link is optional. Premium previews are excluded.
