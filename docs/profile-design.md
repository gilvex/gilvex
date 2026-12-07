# The profile README

## Direction

Bare bones: the Handbook cover from [alialiyev.me](https://alialiyev.me/), one line about what Ali does, and four links (the website, the résumé, email and LinkedIn). Everything else, the achievements, the work history and the contact badges, lives on the website, and the pinned repositories sit under the README. The profile shows a time zone (UTC+4) instead of a location.

Keep the README's line and the website saying the same thing. If the homepage changes what it says Ali does, change the line here too.

## The cover

GitHub READMEs can't load web fonts or CSS, so the cover is a PNG rendered from `design/handbook.html`. Its alt text carries all of its words. The cover is a full orange panel, so it reads in GitHub's light and dark themes.

```sh
python design/render.py
```

The script opens `design/handbook.html` in headless Chrome, measures each part, and screenshots it at twice its CSS size into `assets/`. Fonts (Courier Prime and Homemade Apple) load from Google Fonts, so it needs a network connection. Set `CHROME` to a Chrome or Chromium executable if it isn't in the default Windows location. `design/deck-twin-cad.webp` is Ali's own CAD render of the Deck Twin, the same file the website uses.

GitHub caches images by URL, so if a changed cover keeps showing the old version, rename the file and update its reference in `README.md`.

The fuller Handbook README (chapters, achievement rows, history and badges) is in commit e0c7706 if it's ever wanted back.
