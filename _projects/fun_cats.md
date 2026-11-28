---
layout: page
title: Claire
description: The real senior scientist in the family.
img: assets/img/projects/fun/cats/claire-main.webp
img_position: "50% 20%"
importance: 4
category: fun
libs: [medium_zoom]
---

{% assign claire = site.data.claire %}
{% assign genetics = site.data.claire_genetics %}

<!-- ── Hero ──────────────────────────────────────────────────────────────── -->
<div class="claire-hero">

  <!-- Left: photo only -->
  <div class="claire-hero-img-wrap">
    {% include figure.liquid loading="eager" path="assets/img/projects/fun/cats/claire-main.webp" class="img-fluid" alt="Claire, a gray cat with green eyes, sitting on a cat tower with her tongue out" zoomable=true %}
  </div>

  <!-- Right: lede + genetics panel (with stats row inside) -->
  <div class="claire-hero-right">
    <p class="claire-lede">
      &ldquo;Joined the family in February 2021 and has kept a lap occupied ever
      since.&rdquo;
    </p>

    <div class="claire-genetics">
      <div class="claire-hero-stats">
        <div class="claire-hero-stat">
          <div class="claire-stat-label">Breed</div>
          <div class="claire-stat-val">Domestic Shorthair</div>
        </div>
        <div class="claire-hero-stat">
          <div class="claire-stat-label">Gender</div>
          <div class="claire-stat-val">&#9792; Female</div>
        </div>
        <div class="claire-hero-stat">
          <div class="claire-stat-label">Born</div>
          <div class="claire-stat-val">~2018</div>
        </div>
        <div class="claire-hero-stat">
          <div class="claire-stat-label">Coat</div>
          <div class="claire-stat-val">Gray</div>
        </div>
      </div>

      <div class="claire-section-eyebrow">Basepaws breed analysis</div>

      {% for breed in genetics.breeds %}
      <div class="claire-breed-row">
        <span class="claire-breed-name">{{ breed.name }}</span>
        <div class="claire-breed-track">
          <div class="claire-breed-fill {{ breed.cls }}" style="width: {{ breed.pct }}%"></div>
        </div>
        <span class="claire-breed-pct">{{ breed.pct }}%</span>
      </div>
      {% endfor %}

      <div class="claire-chr-section">
        <div class="claire-section-eyebrow">Chromosome Map</div>
        <div class="claire-chr-grid">
          {% for chr in genetics.chromosomes %}
          <div class="claire-chr-row">
            <span class="claire-chr-label">{{ chr.id }}</span>
            <div class="claire-chr-track">
              {% for seg in chr.segments %}
              <div class="claire-chr-seg {{ seg.cls }}" style="width: {{ seg.width }}%"></div>
              {% endfor %}
            </div>
          </div>
          {% endfor %}
        </div>
        <div class="claire-chr-legend">
          {% for breed in genetics.breeds %}
          <div class="claire-legend-item">
            <div class="claire-legend-dot {{ breed.cls }}"></div>
            <span>{{ breed.name }}</span>
          </div>
          {% endfor %}
        </div>
      </div>
    </div>

  </div>

</div><!-- /claire-hero -->

<!-- ── Section divider ───────────────────────────────────────────────────── -->
<div class="claire-divider">
  <div class="claire-divider-line"></div>
  <span class="claire-divider-text">Life in photos</span>
  <div class="claire-divider-line"></div>
</div>

<!-- ── Timeline ──────────────────────────────────────────────────────────── -->

{% for entry in claire %}

<div class="claire-era">
  <div class="claire-era-header">
    <div class="claire-era-eyebrow">{{ entry.year }}</div>
    <div class="claire-era-title">{{ entry.milestone }}</div>
    <div class="claire-era-location">{{ entry.location }}</div>
  </div>
  <div class="claire-era-photo" style="--img-position: {{ entry.img_position | default: 'center' }}">
    {% include figure.liquid loading="lazy" path=entry.img class="img-fluid" alt=entry.alt zoomable=true %}
  </div>
  {% if entry.caption %}
  <p class="claire-era-caption">{{ entry.caption }}</p>
  {% endif %}
</div>
{% endfor %}
