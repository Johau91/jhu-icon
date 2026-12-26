<a href="https://icon.jhu.kr/en/">
<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="images/banner-en-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="images/banner-en-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-en-dark.svg">
  <img src="images/banner-en-light.svg" alt="jhuicon: 10,000 free SVG icons in line and filled styles" width="100%">
</picture>
</a>

[![SVG check](https://github.com/Johau91/jhu-icon/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Johau91/jhu-icon/actions/workflows/check.yml)
[![Latest release](https://img.shields.io/github/v/release/Johau91/jhu-icon?label=release&color=1763f0)](https://github.com/Johau91/jhu-icon/releases/latest)
[![Number of icons](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ficon.jhu.kr%2Fapi%2Fv1%2Ficons%3Flimit%3D1&query=%24.total&label=icons&color=1763f0)](https://icon.jhu.kr/)
[![MIT license](https://img.shields.io/github/license/Johau91/jhu-icon?color=1763f0)](LICENSE)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-johau91-jhu-icon-040f7e29/badge.svg)](https://www.tensorblock.co/mcp/servers/github-johau91-jhu-icon-040f7e29)
[![jhuicon MCP connector](https://glama.ai/mcp/connectors/kr.jhu/icon/badges/score.svg)](https://glama.ai/mcp/connectors/kr.jhu/icon)
[![Listed on MCP Collection](https://mcpcollection.com/badge/jhuicon.svg)](https://mcpcollection.com/server/jhuicon)
[![jhuicon MCP status](https://mcp.aianytime.net/badge/jhu-icon.svg)](https://mcp.aianytime.net/s/jhu-icon/)

**English** · [한국어](README.ko.md)

**jhuicon** (formerly jhu.icon) has 10,000 free icons, each in line and filled styles. That makes 20,000 SVG files you can search in English or Korean, download, or load from a public API.

**[Browse icons](https://icon.jhu.kr/en/)** · [Download](https://github.com/Johau91/jhu-icon/releases/latest) · [Animated icons](https://icon.jhu.kr/en/animated-icons/) · [API](https://icon.jhu.kr/en/icon-api/) · [Connect your AI](https://icon.jhu.kr/en/icon-api/#mcp)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/styles-en-dark.webp">
  <img src="images/styles-en-light.webp" alt="The same icons in line and filled styles, six stroke widths and six colors" width="100%">
</picture>

## Use an icon

**Copy one.** Find it on [icon.jhu.kr](https://icon.jhu.kr/en/), set the size, color and stroke, then copy the SVG.

**Load one.** No API key needed.

```html
<img src="https://icon.jhu.kr/api/v1/icons/home.svg?style=filled&size=24" width="24" height="24" alt="Home">
```

**Take them all.** Get the ZIP from the [latest release](https://github.com/Johau91/jhu-icon/releases/latest), or open the folders here.

| Folder | Contents |
| --- | --- |
| [`line/`](line) | 10,000 line icons, 1.75 stroke |
| [`filled/`](filled) | 10,000 filled icons |

Every icon is 24 × 24 and uses `currentColor`, so it follows your text color. File names match across both folders, so you can switch style without changing the name.

## 241 categories

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/categories-en-dark.webp">
  <img src="images/categories-en-light.webp" alt="Icons from the 241 categories, grouped by theme" width="100%">
</picture>

<details>
<summary>See all 10,000 line icons</summary>

![All 10,000 line icons](images/all-line.png)

</details>

<details>
<summary>See all 10,000 filled icons</summary>

![All 10,000 filled icons](images/all-filled.png)

</details>

## API

```sh
# Search in English or Korean
curl -G 'https://icon.jhu.kr/api/v1/icons' --data-urlencode 'q=coffee' --data-urlencode 'limit=3'

# Get one SVG
curl 'https://icon.jhu.kr/api/v1/icons/home.svg?style=line&size=32&stroke=2'
```

See the [API reference](https://icon.jhu.kr/en/icon-api/) for every option.

## Connect your AI

Add `https://icon.jhu.kr/mcp` as a **Streamable HTTP** server in any app that supports remote MCP. This example is for apps that read `mcpServers`:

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

Then ask: “Find a shopping cart icon in jhuicon and give me a 32px line SVG.”

| Tool | What it does | Example |
| --- | --- | --- |
| `search_icons` | Finds icons by English or Korean word | `{"query":"home","limit":5}` |
| `get_icon` | Returns SVG code, a URL and license details | `{"name":"home","style":"line","size":24,"stroke":2}` |

## Watch it move

https://github.com/user-attachments/assets/f49d2c4d-0f07-46c8-abb6-be14bfa61715

## Checked files

- **Every push is checked.** [One script](scripts/check_icons.py) confirms that both styles exist, sizes and colors are right, and no SVG contains scripts, links or embedded images.
- **Releases can be verified.** Each ZIP has a checksum and a signed build record. [How to verify](SECURITY.md)
- **Changes are written down.** See the [changelog](CHANGELOG.md) before you update.

## Help out

Missing an icon? [Request it](https://github.com/Johau91/jhu-icon/issues/new?template=icon-request.yml). Spotted one that looks off? [Tell us](https://github.com/Johau91/jhu-icon/issues/new?template=icon-fix.yml). To draw your own, read the [contributing guide](CONTRIBUTING.md).

## License

The free icons and files here use the [MIT license](LICENSE), including for commercial work. Keep the copyright and permission notice with copies or substantial portions. A visible credit link is optional.

The 400 animations exclusive to the All-in-One bundle are not in this repository and are not covered by this license.

<a href="https://icon.jhu.kr/en/"><img src="images/number.webp" alt="The number 10,000 drawn with all 10,000 icons" width="100%"></a>

## Developer integrations

**One icon name. Two styles. From prompt to production.**

Use jhuicon in AI coding workflows and product design. The [developer integrations preview](integrations/README.md) builds local React and Vue components and an offline Figma plugin from the same MIT SVGs. These are development builds, not published packages or a Figma Community listing.
