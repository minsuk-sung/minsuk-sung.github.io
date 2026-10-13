---
title: Blog
title_ko: 블로그
layout: academic
permalink: /blog/
author_profile: false
use_math: false
---

<header class="academic-page-heading">
  <p class="academic-eyebrow">{% include localized.html en="Writing & technical notes" ko="글과 기술 기록" %}</p>
  <h1>{% include localized.html en="Blog" ko="블로그" %}</h1>
  <p>{% include localized.html en="Research notes, experiments, and algorithmic trading." ko="연구 기록, 실험 노트, 그리고 알고리즘 트레이딩." %}</p>
  <nav class="academic-blog-tools" aria-label="Find posts" data-aria-label-en="Find posts" data-aria-label-ko="글 찾기">
    <a href="{{ '/tags/' | relative_url }}">{% include localized.html en="Tags" ko="태그" %}</a>
    <a href="{{ '/categories/' | relative_url }}">{% include localized.html en="Categories" ko="카테고리" %}</a>
    <a href="{{ '/search/' | relative_url }}">{% include localized.html en="Search" ko="검색" %}</a>
    <a href="{{ '/feed.xml' | relative_url }}">RSS</a>
  </nav>
</header>

<div class="academic-blog" lang="ko">
  {% for post in site.posts %}
    {% include archive-single.html type="list" %}
  {% endfor %}
</div>
