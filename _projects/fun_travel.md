---
layout: page
title: Travel
description: Places my wife and I have explored together, mapped from Google Timeline data.
img: assets/img/projects/fun/travel.webp
importance: 5
category: fun
libs: [d3]
scripts: [travel]
# Number of photos in assets/img/projects/fun/travel/ (travel-1.webp, travel-2.webp, ...). The
# Photos section stays hidden at 0. Add `swiper` to `libs` when the first photo goes in.
photo_count: 0
---

{% assign countries = site.data.travel_countries %}
{% assign cities = site.data.travel_cities %}
{% assign continents = countries | map: "continent" | uniq %}

My wife and I try to get abroad once or twice a year, plus domestic trips when we can. We'd rather go back to places we love than keep adding new ones. France is the one we keep returning to: our honeymoon on the Côte d'Azur, a second trip from Paris down to Lake Annecy, and most recently Barcelona to Toulouse.

<div class="travel-stats mb-4">
  <div class="travel-stat">
    <span class="travel-stat-val">{{ countries | size }}</span>
    <span class="travel-stat-label">countries</span>
  </div>
  <div class="travel-stat">
    <span class="travel-stat-val">{{ continents | size }}</span>
    <span class="travel-stat-label">continents</span>
  </div>
  <div class="travel-stat">
    <span class="travel-stat-val">{{ cities | size }}</span>
    <span class="travel-stat-label">cities</span>
  </div>
</div>

<div id="travel-map-wrap" class="travel-map-wrap mb-2">
  <svg id="travel-map-svg" class="travel-map-svg" viewBox="0 0 960 500" preserveAspectRatio="xMidYMid meet"></svg>
  <p id="travel-map-loading" class="travel-map-loading" role="status">Loading map…</p>
  <div id="travel-map-tooltip" class="travel-map-tooltip" aria-hidden="true"></div>
  <button id="travel-map-reset" class="travel-map-reset-btn" title="Reset zoom">
    <i class="fa-solid fa-compress"></i>
  </button>
</div>
<p class="travel-map-hint"><span class="travel-hint-pointer"><span>Ctrl + scroll to zoom</span> <span>drag to pan</span> <span>double-click to reset</span> <span>hover a country for city clusters</span> <span>click to expand below</span></span><span class="travel-hint-touch"><span>Pinch to zoom</span> <span>drag to pan</span> <span>tap a country for city clusters</span></span></p>
<div class="travel-map-legend mb-4">
{%- for continent in continents %}
  <span class="travel-legend-swatch travel-legend-{{ continent | slugify }}"></span><span class="travel-legend-label">{{ continent }}</span>
{%- endfor %}
  <span class="travel-legend-swatch travel-legend-city"></span><span class="travel-legend-label">Cities</span>
</div>

## Countries and cities

<div id="travel-bars-wrap" class="travel-bars-wrap mb-5"></div>

<h2 id="travel-photos-heading" style="display:none">Photos</h2>

<div id="travel-gallery-section" style="display:none">
  <div class="swiper mySwiper mt-3" id="travelSwiper" style="display:none">
    <div class="swiper-wrapper" id="travelSwiperWrapper"></div>
    <div class="swiper-pagination"></div>
    <div class="swiper-button-prev"></div>
    <div class="swiper-button-next"></div>
  </div>
  <div class="travel-gallery-placeholder" id="travelGalleryPlaceholder">
    <i class="fa-regular fa-images fa-2x"></i>
    <p>No travel photos yet. Check back later.</p>
  </div>
</div>

{% comment %} Data for assets/js/pages/travel.js, written at build time; it changes with the data files, as does the page. {% endcomment %}
<script>
window._travelData = {
  countries: {{ countries | map: "name" | jsonify }},
  cities: {{ cities | jsonify }},
  rawCountries: {{ countries | jsonify }},
  geojsonUrl: '{{ "/assets/json/world-countries.geojson" | relative_url }}',
  photoBase: '{{ "/assets/img/projects/fun/travel/travel-" | relative_url }}',
  photoCount: {{ page.photo_count | default: 0 }}
};
</script>
