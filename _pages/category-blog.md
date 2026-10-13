---
title: Blog
layout: academic
permalink: /blog/
author_profile: false
use_math: false
---

<header class="academic-page-heading">
  <p class="academic-eyebrow">Writing &amp; technical notes</p>
  <h1>Blog</h1>
  <p>연구 기록, 실험 노트, 그리고 알고리즘 트레이딩.</p>
  <nav class="academic-blog-tools" aria-label="Find posts">
    <a href="{{ '/tags/' | relative_url }}">Tags</a>
    <a href="{{ '/categories/' | relative_url }}">Categories</a>
    <a href="{{ '/search/' | relative_url }}">Search</a>
    <a href="{{ '/feed.xml' | relative_url }}">RSS</a>
  </nav>
</header>

<div class="academic-blog">
  {% for post in site.posts %}
    {% include archive-single.html type="list" %}
  {% endfor %}
</div>
