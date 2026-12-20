---
layout: page
permalink: /publications/
title: Publications
description: Papers and preprints with animated schematics
nav: true
nav_order: 2
---

`*` denotes equal contribution.

{% assign categories = "Preprints|Journal Papers|Conference Papers|Theses" | split: "|" %}
{% for category in categories %}
{% assign papers = site.data.papers | where: "category", category %}
{% if papers.size > 0 %}
<h2>{{ category }}</h2>
{% for paper in papers %}
{% include paper.liquid paper=paper %}
{% endfor %}
{% endif %}
{% endfor %}

## Thesis Supervision

- NNF Best Thesis Award and Nordic Navigation Board annual scholarship for thesis work in navigation. Role: supervisor. [Thesis](https://lnkd.in/dThc2yUx).

<script defer src="{{ '/assets/js/paper-scenes.js' | relative_url }}"></script>
