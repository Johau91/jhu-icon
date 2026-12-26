<a href="https://icon.jhu.kr/">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="images/banner-ko-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="images/banner-ko-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-ko-dark.svg">
  <img src="images/banner-ko-light.svg" alt="jhuicon: 한글로 찾는 무료 SVG 아이콘 10,000종" width="100%">
</picture>
</a>

[![SVG 자동 검사](https://github.com/Johau91/jhu-icon/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Johau91/jhu-icon/actions/workflows/check.yml)
[![최신 버전](https://img.shields.io/github/v/release/Johau91/jhu-icon?label=release&color=1763f0)](https://github.com/Johau91/jhu-icon/releases/latest)
[![아이콘 수](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ficon.jhu.kr%2Fapi%2Fv1%2Ficons%3Flimit%3D1&query=%24.total&label=icons&color=1763f0)](https://icon.jhu.kr/)
[![MIT 라이선스](https://img.shields.io/github/license/Johau91/jhu-icon?color=1763f0)](LICENSE)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-johau91-jhu-icon-040f7e29/badge.svg)](https://www.tensorblock.co/mcp/servers/github-johau91-jhu-icon-040f7e29)
[![jhuicon MCP connector](https://glama.ai/mcp/connectors/kr.jhu/icon/badges/score.svg)](https://glama.ai/mcp/connectors/kr.jhu/icon)

[English](README.md) · **한국어**

**jhuicon**(구 jhu.icon)은 한글과 영어로 찾는 무료 아이콘 10,000종이에요. 선형과 채움형을 합쳐 SVG 20,000개를 내려받거나 API로 바로 불러올 수 있어요.

**[아이콘 찾기](https://icon.jhu.kr/)** · [내려받기](https://github.com/Johau91/jhu-icon/releases/latest) · [움직이는 아이콘](https://icon.jhu.kr/animated-icons/) · [API](https://icon.jhu.kr/icon-api/) · [AI에 연결하기](https://icon.jhu.kr/icon-api/#mcp)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/styles-ko-dark.webp">
  <img src="images/styles-ko-light.webp" alt="같은 아이콘을 선형과 채움형, 여섯 가지 선 두께와 색으로 보여 주는 그림" width="100%">
</picture>

## 쓰는 방법

**하나만 복사하기** · [icon.jhu.kr](https://icon.jhu.kr/)에서 찾아 크기, 색, 선 두께를 맞추고 SVG를 복사해요.

**주소로 불러오기** · 키 없이 바로 쓸 수 있어요.

```html
<img src="https://icon.jhu.kr/api/v1/icons/home.svg?style=filled&size=24" width="24" height="24" alt="홈">
```

**전부 받기** · [최신 버전](https://github.com/Johau91/jhu-icon/releases/latest)에서 ZIP을 받거나 아래 폴더를 여세요.

| 폴더 | 내용 |
| --- | --- |
| [`line/`](line) | 선형 SVG 10,000개, 선 두께 1.75 |
| [`filled/`](filled) | 채움형 SVG 10,000개 |

모두 24 × 24 크기이고 `currentColor`를 써서 글자색을 그대로 따라가요. 두 폴더의 파일 이름이 같아서 이름을 바꾸지 않고 스타일만 바꿀 수 있어요.

## 241개 분류

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/categories-ko-dark.webp">
  <img src="images/categories-ko-light.webp" alt="주제별로 모은 241개 분류 아이콘 미리보기" width="100%">
</picture>

<details>
<summary>선형 10,000종 모두 보기</summary>

![선형 아이콘 10,000종](images/all-line.png)

</details>

<details>
<summary>채움형 10,000종 모두 보기</summary>

![채움형 아이콘 10,000종](images/all-filled.png)

</details>

## API

```sh
# 한글이나 영어로 검색
curl -G 'https://icon.jhu.kr/api/v1/icons' --data-urlencode 'q=기도손' --data-urlencode 'limit=3'

# SVG 하나 받기
curl 'https://icon.jhu.kr/api/v1/icons/home.svg?style=line&size=32&stroke=2'
```

모든 옵션은 [API 문서](https://icon.jhu.kr/icon-api/)에 있어요.

## AI에 연결하기

원격 MCP를 지원하는 AI 앱에 `https://icon.jhu.kr/mcp`를 **Streamable HTTP**로 추가하세요. 아래는 `mcpServers` 설정을 쓰는 앱의 예시예요.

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

연결한 뒤 이렇게 말해 보세요. “jhuicon에서 장바구니 아이콘을 찾아 32px 선형 SVG로 가져와 줘.”

| 도구 | 하는 일 | 예시 |
| --- | --- | --- |
| `search_icons` | 한글이나 영어로 아이콘 찾기 | `{"query":"홈","limit":5}` |
| `get_icon` | SVG 코드, 주소, 라이선스 가져오기 | `{"name":"home","style":"line","size":24,"stroke":2}` |

## 영상으로 보기

https://github.com/user-attachments/assets/f49d2c4d-0f07-46c8-abb6-be14bfa61715

## 믿고 쓰는 파일

- **올릴 때마다 검사해요.** [검사 코드](scripts/check_icons.py)가 두 스타일이 모두 있는지, 크기와 색이 맞는지, 스크립트나 링크, 숨은 그림이 없는지 확인해요.
- **받은 파일을 확인할 수 있어요.** ZIP마다 확인용 값과 서명된 제작 기록이 있어요. [확인하는 방법](SECURITY.md)
- **바뀐 내용을 남겨요.** 새 버전으로 바꾸기 전에 [변경 기록](CHANGELOG.md)을 보세요.

## 함께 만들기

찾는 아이콘이 없으면 [요청해 주세요](https://github.com/Johau91/jhu-icon/issues/new?template=icon-request.yml). 어색한 아이콘은 [알려 주세요](https://github.com/Johau91/jhu-icon/issues/new?template=icon-fix.yml). 직접 그려 보내려면 [참여 방법](CONTRIBUTING.md#한국어)을 읽어 주세요.

## 라이선스

무료 아이콘과 이 저장소의 자료는 [MIT 라이선스](LICENSE)로 제공해요. 상업용으로도 쓸 수 있어요. 복사본이나 주요 부분을 배포할 때는 저작권과 허가문을 함께 넣어 주세요. 사이트에 출처 링크를 다는 것은 선택이에요.

올인원 전용 움직이는 아이콘 400종은 이 저장소에 없고 이 라이선스에 포함되지 않아요.

<a href="https://icon.jhu.kr/"><img src="images/number.webp" alt="아이콘 10,000개로 그린 숫자 10,000" width="100%"></a>

## 개발자 연동

**하나의 아이콘 이름, 두 가지 스타일. AI 코딩부터 실제 제품까지.**

[개발자 연동 프리뷰](integrations/README.md)에서 동일한 MIT SVG로 React·Vue 컴포넌트와 오프라인 Figma 플러그인을 빌드할 수 있어요. 개발 버전이며 아직 npm이나 Figma Community에 공개된 제품은 아니에요.
