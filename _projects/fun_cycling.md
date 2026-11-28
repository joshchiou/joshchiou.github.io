---
layout: page
title: Cycling
description: Six bikes, a slow cooker full of chain wax, and a couple years of ride data.
img: assets/img/projects/fun/cycling-acadia.webp
og_image: /assets/img/projects/og/cycling-acadia.jpg
importance: 2
category: fun
libs: [echarts]
scripts: [cycling]
---

{% assign stats = site.data.cycling_stats %}
{% assign total_miles = stats.total_distance_km | times: 0.621371 | round %}
{% assign total_ft = stats.total_elevation_m | times: 3.28084 | round %}
{% assign bikes = site.data.bikes %}

<p class="mb-4">I ride a 2002 LeMond Zurich 18 miles to commute to work and back, year-round. Ice is basically the only thing that stops me. On weekends my wife and I pick whichever bikes fit the terrain: road loops around the Fells and out to Nahant, or gravel days in Acadia and Beaver Brook. We also try to find bike trips wherever we travel.</p>

<h2 class="page-chapter">By the numbers</h2>

{% if stats.total_rides %}

<div class="row mb-2 text-center">
  <div class="col-4">
    <div class="h3 mb-0">{{ stats.total_rides }}</div>
    <small class="text-muted">rides</small>
  </div>
  <div class="col-4">
    <div class="h3 mb-0">{% include commas.liquid n=total_miles %}</div>
    <small class="text-muted">miles</small>
  </div>
  <div class="col-4">
    <div class="h3 mb-0">{{ total_ft | divided_by: 1000 }}k</div>
    <small class="text-muted">ft climbed</small>
  </div>
</div>
{% assign first_month = stats.monthly | first %}
<p class="cycling-stats-scope text-center">All time, since {{ first_month.month | append: "-01" | date: "%B %Y" }}</p>
<div class="text-center mb-1" style="font-size: 0.82rem; color: var(--global-text-color-light);">
  <span id="stat-streak"></span><span id="stat-streak-sep" style="display:none"> &nbsp;·&nbsp; </span><span id="stat-best-streak"></span>
</div>
<p id="stat-pace" class="cycling-year-line text-center mb-4"></p>
{% else %}
<p class="text-muted">Stats updating. Check back soon.</p>
{% endif %}

<div id="last-ride-card" class="mb-4" style="display:none">
  <small class="text-muted">Last ride: <span id="last-ride-date"></span> · <span id="last-ride-dist"></span></small>
</div>

<div class="chart-toggle chart-view-tabs mb-2">
  <button class="chart-toggle-btn chart-view-btn active" aria-pressed="true" data-view="calendar">Calendar</button>
  <button class="chart-toggle-btn chart-view-btn" aria-pressed="false" data-view="monthly">Monthly</button>
  <button class="chart-toggle-btn chart-view-btn" aria-pressed="false" data-view="cumulative">Cumulative</button>
</div>

<div id="cycling-calendar" class="cycling-chart-pane"></div>
<div id="cycling-monthly" class="cycling-chart-pane" style="display:none; height: 280px;"></div>
<div id="cycling-cumulative" class="cycling-chart-pane" style="display:none; height: 250px;"></div>

<p class="text-muted mt-1 mb-2"><small id="chart-caption">Each cell is one day; color shows miles ridden.</small></p>

<a href="https://strava.app.link/gjWmumzIT2b" class="strava-link" target="_blank" rel="noopener">
  <i class="fa-brands fa-strava" aria-hidden="true"></i> Rides through June 2026 on Strava
</a>

<h2 class="page-chapter">Highlights</h2>

<p class="text-muted mb-3">A few rides that stand out.</p>

<div class="featured-rides">
  {% for ride in site.data.featured_rides %}
  <div class="featured-ride-card">
    <img class="featured-ride-img" src="{{ ride.image }}" alt="{{ ride.title }}" loading="lazy">
    <div class="featured-ride-body">
      <h3 class="featured-ride-title">{{ ride.title }}</h3>
      <p class="featured-ride-meta">{{ ride.location }} · {{ ride.distance_km | times: 0.621371 | round }} mi</p>
      <p class="featured-ride-story">{{ ride.story }}</p>
    </div>
  </div>
  {% endfor %}
</div>

<h2 class="page-chapter">The bikes</h2>

<p class="text-muted mb-4">All six are vintage frames I found on Craigslist and rebuilt in my basement: four LeMond road bikes, plus two late-1990s Specialized Stumpjumpers I converted to gravel bikes, inspired by builds on r/xbiking. I do all the wrenching myself, from cable swaps and bearing overhauls to full drivetrain upgrades. All the drivetrains run on hot-waxed chain: strip the factory grease, melt wax in a slow cooker, dip, and re-dip every few hundred miles or whenever I remember.</p>

<div class="bike-carousel">
  <div class="bike-carousel-viewport">
    <div class="bike-carousel-track" id="bikeTrack">
      {% for bike in bikes %}
      <div class="bike-card bike-carousel-slide">
        <div class="bike-card-img-wrap">
          {% if bike.image %}
            <img src="{{ bike.image | relative_url }}" alt="{{ bike.name }}" loading="lazy">
          {% else %}
            <div class="bike-card-placeholder">
              <i class="fa-solid fa-bicycle"></i>
            </div>
          {% endif %}
        </div>
        <div class="bike-card-body">
          <div class="bike-card-header">
            <div>
              <h3 class="bike-card-title">{{ bike.year }} {{ bike.name }}</h3>
            </div>
            {% if bike.status %}
              <span class="bike-card-status">{{ bike.status }}</span>
            {% endif %}
          </div>
        </div>
        <div class="bike-card-details">
          {% for group in bike.groups %}
            <div class="bike-chip-group">
              <span class="bike-chip-group-label">{{ group.label }}</span>
              <div class="bike-chip-list">
                {% for item in group.items %}
                  <span class="bike-chip">{{ item }}</span>
                {% endfor %}
              </div>
            </div>
          {% endfor %}
        </div>
        <button class="bike-card-toggle" aria-expanded="false" aria-label="Show specs">
          <span>Specs</span> <i class="fa-solid fa-chevron-down"></i>
        </button>
      </div>
      {% endfor %}
    </div>
  </div>
  <div class="bike-carousel-controls" id="bikeControls">
    <button class="bike-carousel-btn" id="bikePrev" aria-label="Previous bike">
      <i class="fa-solid fa-chevron-left"></i>
    </button>
    <div class="bike-carousel-dots" id="bikeDots"></div>
    <button class="bike-carousel-btn" id="bikeNext" aria-label="Next bike">
      <i class="fa-solid fa-chevron-right"></i>
    </button>
  </div>
</div>

{% comment %} Data for assets/js/pages/cycling.js, written at build time. {% endcomment %}
<script>
window._cyclingData = {
  monthly: {{ site.data.cycling_stats.monthly | jsonify }},
  calendar: {{ site.data.cycling_calendar | jsonify }}
};
</script>

<p class="text-muted text-right mt-4 mb-0" style="font-size: 0.75rem;">Rides through June 2026 from Strava, since then from Apple Health · last ride {{ stats.last_ride | date: "%b %-d, %Y" | default: "n/a" }}</p>
