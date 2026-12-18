# Glaux

AQA A level PE revision app, live at https://glaux-academy.co.uk/revision

- `revision/` the live app (built single-file index.html, self-hosted fonts, icons, offline service worker)
- `privacy/` privacy page
- `src/` source: app.html template + aqa/*.js content, `python3 build.py` builds index.html
- `tools/deploy.py <built index.html>` copies the build into revision/ with local fonts
