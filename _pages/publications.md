---
title: Publications
title_ko: 논문
layout: academic
permalink: /publications/
author_profile: false
use_math: false
---

{% assign publications = site.data.publications %}
<header class="academic-page-heading">
  <p class="academic-eyebrow">{% include localized.html en="Peer-reviewed papers" ko="심사를 거친 논문" %}</p>
  <h1>{% include localized.html en="Publications" ko="논문" %}</h1>
  <p>{% assign count = publications | size %}{% capture summary_en %}{{ count }} conference papers. Also listed on Google Scholar.{% endcapture %}{% capture summary_ko %}학회 논문 {{ count }}편. Google Scholar에서도 볼 수 있습니다.{% endcapture %}{% include localized.html en=summary_en ko=summary_ko %} <a href="https://scholar.google.com/citations?user=_tRU3aIAAAAJ&hl=ko">Google Scholar <span aria-hidden="true">↗</span></a></p>
</header>

<div class="academic-section academic-publications">
  {% assign years = publications | map: "year" | uniq %}
  {% for year in years %}
    {% assign items = publications | where: "year", year %}
    <section class="academic-year" aria-labelledby="year-{{ year }}">
      <h2 id="year-{{ year }}">{{ year }}</h2>
      {% include publication-list.html publications=items %}
    </section>
  {% endfor %}
</div>
