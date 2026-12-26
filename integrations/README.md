# jhuicon for AI-powered product design

**One icon name. Two styles. From prompt to production.**

jhuicon is a free MIT icon library for designers and developers, with 10,000 icon names and matching line and filled SVGs. Use the same asset in your AI coding assistant, application and design file without inventing new names.

## Build local integrations

These are development previews, not published npm packages or a Figma Community listing. The source artwork and license are unchanged.

```sh
python3 scripts/check_icons.py
python3 scripts/audit_geometry.py > geometry-review.csv
python3 scripts/build_integrations.py --out dist-integrations
```

The builder creates identical names for React and Vue, uses the original SVG geometry and paint, provides TypeScript declarations, supports color/size/stroke for line icons, and exposes direct per-icon imports. The packages intentionally remain private until the registry scope and release policy are confirmed.

```sh
cd dist-integrations/react && npm pack
# In a React application, npm install /path/to/jhuicon-react-0.1.0.tgz
```

```tsx
import Home from '@jhuicon/react/line/home';
import HomeFilled from '@jhuicon/react/filled/home';

<Home size={24} strokeWidth={2} aria-label="Home" />
<HomeFilled size={24} aria-label="Home" />
```

For Vue, pack `dist-integrations/vue` the same way.

```vue
<script setup>
import Home from '@jhuicon/vue/line/home'
</script>
<template><Home :size="24" :stroke-width="2" aria-label="Home" /></template>
```

Named barrel exports use the `Icon` prefix (for example `IconHome`, `IconHomeFilled`). Prefer individual imports, especially in development, to avoid loading the full 20,000-component index. SVG attributes/ARIA attributes pass through. The MIT copyright and permission notice travels with each package.

## Figma development plugin

1. In Figma Desktop, create a development plugin and retain its generated plugin ID.
2. Build into a fresh directory, passing that ID:
   ```sh
   python3 scripts/build_integrations.py --out dist-figma --figma-id YOUR_FIGMA_GENERATED_ID
   ```
3. Import `dist-figma/figma/manifest.json` via Plugins → Development → Import plugin from manifest.
4. Search by English icon name, choose line or filled, click an icon to insert an editable vector. The preview is an offline bundle with no network permission. Korean search is currently provided by the website/API/MCP, not this offline Figma preview.

The generated manifest without an ID is a template only. Test installation, insertion, layer editability, dark mode, and performance on real Figma Desktop before submitting to Community. No publication is automated.

## AI coding agent workflow

Connect the existing remote MCP endpoint `https://icon.jhu.kr/mcp` (Streamable HTTP). Example request:

> Find a cart icon in jhuicon. Use the exact returned icon name, prefer line style at 24 px, and import the matching component if the local package is installed; otherwise use the returned licensed SVG. Do not substitute fabricated names.

The [existing API and MCP guide](https://icon.jhu.kr/en/icon-api/) remains the reference.

## Design QA and release gate

- Run the existing SVG validator on all 20,000 files; preserve stable names, size, viewBox, line widths and license.
- Review the geometry report for exact duplicates (not equivalent paths or perceptual duplicates). Check a representative screen-sized grid of both styles, especially hands, dense symbols, UI states and filled negative space. Flag small-size readability and unwanted clipping; do not automatically delete or change any icon.
- Test framework packages after building: `npm install --prefix dist-integrations --no-audit --no-fund react@19 react-dom@19 vue@3 @vue/server-renderer@3`, then `node tests/integrations-smoke.mjs dist-integrations`.
- Before a public release, verify package scopes/ownership, install from a packed tarball, type-check imports, test app tree-shaking, test Figma Desktop, align website and README branding and confirm publication policy. Do not change names or claim all icons were visually reviewed based on the structural validator.
