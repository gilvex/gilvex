# The profile handbook

## Direction

The profile README is a shorter copy of the homepage at [alialiyev.me](https://alialiyev.me/): "A Handbook for People I Haven't Met Yet". It has a typewriter voice (Courier Prime, with one handwritten line in Homemade Apple), an orange blueprint cover with the Deck Twin CAD drawing, numbered chapters, achievements styled like game achievement rows, the work history and badge-style contact links. Side projects are a single line, because the pinned repositories already sit under the README. The profile shows a time zone (UTC+4) instead of a location.

Keep the README and the website saying the same things. When the homepage copy, achievements or history change, change them here too.

## What is text and what is an image

GitHub READMEs can't load web fonts or CSS, so the cover, the achievements, the Yandex badge and the contact badges are PNG images rendered from `design/handbook.html`. Every image has alt text that carries its full content. Headings, the welcome text, the questions, the history table and every link target stay as Markdown, so the profile is still useful without images.

The achievements image and the badges have transparent edges and their own dark or coloured fills, so they read in both GitHub's light and dark themes. The cover is a full orange panel.

## Rendering the images

```sh
python design/render.py
```

The script opens `design/handbook.html` in headless Chrome, measures each part, and screenshots it at twice its CSS size into `assets/`. Fonts load from Google Fonts, so it needs a network connection. Set `CHROME` to a Chrome or Chromium executable if it isn't in the default Windows location. `design/deck-twin-cad.webp` is Ali's own CAD render of the Deck Twin, the same file the website uses.

To change text inside an image, edit `design/handbook.html` and run the script again. GitHub caches images by URL, so if a changed image keeps showing the old version, rename the file and update its reference in `README.md`.

## Checking a change

Preview the rendered README on GitHub, not only the raw Markdown: check that images load, the contents links jump to their chapters, the badges link correctly, and the page reads in light and dark themes and at phone width.
