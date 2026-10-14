# Minsuk Sung · 성민석

Researcher profile, project portfolio, and CV at https://minsuksung.com.
Built with Jekyll and the Minimal Mistakes theme; hosted on GitHub Pages.

## Content

- Home: index.html
- Academic profile and links: _data/profile.yml
- Publications: _data/publications.yml (rendered at /publications/ and in the home page's selected list)
- News: _data/news.yml (home page)
- Project summaries: _data/projects.yml
- CV: _pages/cv.md and _includes/cv/en.md / _includes/cv/ko.md
- Navigation: _data/navigation.yml
- Academic styles: assets/css/academic.css

The blog is disabled. Posts are kept in _posts/ but not built (`published: false` in
_config.yml defaults); the blog, tag, category, search, and feed routes are retired.

## Language and fonts

The header switches between English and Korean. English is the default; a
visitor's toggle choice or an explicit ?lang=ko link selects Korean, and the
selection is retained between pages and reloads. Without JavaScript, the English
profile and CV remain readable.

Edit both language variants when changing profile/project data, localized template
labels, or CV Markdown. About reuses the CV content so both pages stay consistent.
Typography uses Pretendard Variable v1.3.9 through its dynamic subset stylesheet;
article code blocks keep the theme's monospace font.

## Local preview

Use Ruby 3.3 and Bundler:

    bundle install
    bundle exec jekyll serve

Open http://localhost:4000. To validate a production build:

    bundle exec jekyll build
    python3 scripts/check_site.py _site

The Site validation GitHub Actions workflow performs the same build and link checks and uploads a site-preview artifact.

## Domain

GitHub Pages publishes the main branch. CNAME and _config.yml use minsuksung.com.
Cloudflare DNS records can use DNS-only CNAME flattening:

| Name | Type | Target | Proxy |
| --- | --- | --- | --- |
| @ | CNAME | minsuk-sung.github.io | DNS only |
| www | CNAME | minsuk-sung.github.io | DNS only |


## Design

Academic palette, typography, keyboard focus, and responsive-layout guidance were drawn from
[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).
The design and implementation notes are in docs/superpowers/.

Theme attribution: [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes), MIT license. See LICENSE.
