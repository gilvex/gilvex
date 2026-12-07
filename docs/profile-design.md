# The profile README

## Direction

Plain text and a few badges. A short greeting, one line about what Ali does (the same line as the Welcome chapter on [alialiyev.me](https://alialiyev.me/)), and four badge links: the website, the résumé, email and LinkedIn. No large images. The achievements, the work history and the Handbook cover live on the website, and the pinned repositories sit under the README. The profile shows a time zone (UTC+4) instead of a location.

Keep the README's line and the website saying the same thing. If the homepage changes what it says Ali does, change the line here too.

## Badges

The badges are flat-square [shields.io](https://shields.io/) badges in the website's colours: orange `#C2410C` and LinkedIn blue `#0A66C2`; ink badges were too dark on GitHub's dark theme. They're saved as SVG files in `assets/` rather than linked live, because shields.io and GitHub's image proxy sometimes time out and show a broken image. To change one, download a new badge from shields.io into `assets/` (for example `https://img.shields.io/badge/Email-C2410C?style=flat-square&logo=gmail&logoColor=white`). Simple Icons has no LinkedIn logo, so the LinkedIn badge was made with its logo passed as a base64 SVG data URI in the `logo` parameter.

## Earlier versions

- e0c7706: the full Handbook README (cover, chapters, achievement rows, history and contact badges, rendered by `design/render.py`).
- bf826dc: the Handbook cover with one line and four links.
