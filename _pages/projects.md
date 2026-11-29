---
layout: page
title: projects
permalink: /projects/
description: Research programs and personal projects.
nav: true
nav_order: 3
display_categories: [work, fun]
---

<div class="projects">
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  {% comment %} Work cards run newest first; importance counts up with time. {% endcomment %}
  {% if category == "work" %}{% assign sorted_projects = sorted_projects | reverse %}{% endif %}
  <div class="row row-cols-1 row-cols-md-3{% if category == "fun" %} projects-compact{% endif %}">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endfor %}
</div>
