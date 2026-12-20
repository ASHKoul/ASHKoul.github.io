---
layout: about
title: About
permalink: /
announcements:
  enabled: true
  limit: 4
---

## Research

{% for paper in site.data.papers limit: 4 %}
{% include paper.liquid paper=paper latest=forloop.first %}
{% endfor %}

[View all publications →]({{ '/publications/' | relative_url }})

<script defer src="{{ '/assets/js/paper-scenes.js' | relative_url }}"></script>
