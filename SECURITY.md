# Security · 보안 안내

## Report a problem

Please report security problems privately through [GitHub's private report form](https://github.com/Johau91/jhu-icon/security/advisories/new). Do not open a public issue.

This covers the SVG files in this repository, the release ZIP, the website `icon.jhu.kr`, its API and its MCP server. Fixes go to the newest version only.

## What is checked

Every push runs [`scripts/check_icons.py`](scripts/check_icons.py). It rejects SVG files with scripts, event attributes, links, external files, embedded images or styles. Release ZIPs come with a SHA-256 checksum and a signed GitHub build record:

```sh
shasum -a 256 -c SHA256SUMS
gh attestation verify jhu-icon-1.0.0.zip -R Johau91/jhu-icon
```

## 보안 문제 신고

보안 문제는 [깃허브 비공개 신고](https://github.com/Johau91/jhu-icon/security/advisories/new)로 알려 주세요. 공개 문의에는 올리지 말아 주세요.

이 저장소의 SVG 파일, 배포 ZIP, `icon.jhu.kr` 사이트와 API, MCP 서버가 모두 해당돼요. 수정은 최신 버전에만 반영합니다.

파일을 올릴 때마다 스크립트, 외부 링크, 숨은 그림이 든 SVG가 없는지 자동으로 검사해요. 배포 ZIP이 원본 그대로인지는 위의 두 명령으로 확인할 수 있어요.
