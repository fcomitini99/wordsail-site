# WordSail site

Static, tracker-free pages for the WordSail Android app (package `app.wordsail`), served by GitHub Pages at https://fcomitini99.github.io/wordsail-site/

- `privacy/<lang>.html` is the privacy policy in 13 languages (en, it, es, fr, de, pt-BR, ru, ja, ko, zh-CN, pl, hi, ar). The English URL is declared in Google Play, so keep the file names unchanged.
- All pages are generated from `tools/build_privacy.py`. Edit the texts there, then run `python3 tools/build_privacy.py` from the repository root.
- No cookies, no JavaScript, no external requests.
