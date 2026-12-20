---
layout: about
title: About
permalink: /
subtitle: PhD student at Linköping University

profile:
  align: right
  image: ashwani-koul.jpg
  image_circular: false
  more_info: >
    <div class="profile-meta">
      <p class="profile-location">Linköping, Sweden</p>
      <p><a href="mailto:ashwani.koul@liu.se">ashwani.koul@liu.se</a></p>
      <p><a href="https://liu.se/en/employee/ashko26">Linköping University profile</a></p>
    </div>

selected_papers: false # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page

announcements:
  enabled: true # includes a list of news items
  scrollable: true # adds a vertical scroll bar if there are more than 3 news items
  limit: 5 # leave blank to include all the news in the `_news` folder

latest_posts:
  enabled: false
  scrollable: true # adds a vertical scroll bar if there are more than 3 new posts items
  limit: 3 # leave blank to include all the blog posts
---

I am a PhD student at Linköping University, Sweden, working on target detection, tracking, and localization in underwater environments. My research combines statistical signal processing, active SONAR, and sensor fusion.

I am supervised by [Isaac Skog](https://www.kth.se/profile/skog?l=sv) at KTH and [Gustaf Hendeby](https://www.hendeby.se/) at Linköping University.

## Research

<section class="featured-paper">
  <div class="paper-art" role="img" aria-label="Sonar reaches the target directly and via longer paths reflected from the surface and seabed.">
    <svg viewBox="0 0 480 174" role="presentation">
      <defs>
        <linearGradient id="depth" x2="0" y2="1">
          <stop stop-color="#21666d" />
          <stop offset="1" stop-color="#092532" />
        </linearGradient>
      </defs>
      <rect width="480" height="174" fill="url(#depth)" />
      <path d="M0 26H480" stroke="#90d5d4" />
      <path d="M0 153Q125 141 240 151T480 149V174H0Z" fill="#315058" />
      <g fill="none" stroke-width="2">
        <path class="echo" pathLength="1" d="M48 98L228 26L432 108" stroke="#88ede2" />
        <path class="echo" pathLength="1" d="M48 98L256 152L432 108" stroke="#88ede2" />
        <path class="echo direct" pathLength="1" d="M48 98L432 108" stroke="#ffcb82" />
      </g>
      <circle cx="48" cy="98" r="6" fill="white" />
      <circle cx="432" cy="108" r="6" fill="#ffcb82" />
      <g fill="white" font-size="12" text-anchor="middle">
        <text x="228" y="18">Surface reflection</text>
        <text x="240" y="94">Direct path</text>
        <text x="256" y="168">Bottom reflection</text>
        <text x="48" y="122">Sonar</text>
        <text x="432" y="91">Target</text>
      </g>
    </svg>
  </div>
  <div class="featured-paper-content">
    <p class="paper-kicker">Featured preprint · 2026</p>
    <h3><a href="https://arxiv.org/abs/2608.20206">A Computationally Efficient Likelihood Approximation for Target Tracking in Time-Varying Multipath Channels</a></h3>
    <p class="paper-authors"><strong>Ashwani Koul</strong>, Gustaf Hendeby, and Isaac Skog</p>
    <p>A physics-motivated approximation for Bernoulli track-before-detect filtering that accounts for time-varying multipath directly in raw sonar measurements, without full joint target-background inference.</p>
    <p class="research-links"><a href="https://arxiv.org/abs/2608.20206">arXiv:2608.20206</a><a href="https://arxiv.org/pdf/2608.20206">PDF</a><a href="/publications/">All publications</a></p>
  </div>
</section>

<h3 class="research-section-label">Research themes</h3>
<div class="research-grid">
  <article class="research-card">
    <div class="research-card-icon" aria-hidden="true">01 / TRACKING</div>
    <div class="research-card-body">
      <h3>Active Sonar and Multipath Tracking</h3>
      <p>Track-before-detect methods that preserve weak target evidence in time-varying underwater channels.</p>
      <p class="research-links"><a href="https://arxiv.org/abs/2608.20206">Likelihood approximation</a><a href="https://doi.org/10.23919/FUSION67272.2026.11726709">Active sonar tracking</a></p>
    </div>
  </article>

  <article class="research-card">
    <div class="research-card-icon" aria-hidden="true">02 / LOCALIZATION</div>
    <div class="research-card-body">
      <h3>Underwater Localization and Synchronization</h3>
      <p>Positioning and time synchronization for distributed sensor networks using communication signals.</p>
      <p class="research-links"><a href="https://ieeexplore.ieee.org/document/11245005">OCEANS 2025</a><a href="https://ieeexplore.ieee.org/document/11124126">FUSION 2025</a></p>
    </div>
  </article>

  <article class="research-card">
    <div class="research-card-icon" aria-hidden="true">03 / ESTIMATION</div>
    <div class="research-card-body">
      <h3>Sparse Estimation and Source Localization</h3>
      <p>High-resolution direction-of-arrival estimation and robust acoustic source localization at low SNR.</p>
      <p class="research-links"><a href="https://doi.org/10.1016/j.dsp.2022.103388">Digital Signal Processing</a><a href="/publications/">Related work</a></p>
    </div>
  </article>
</div>

## Recent Publications

<div class="publication-list">
  <article class="publication-item">
    <p class="publication-year">2026 · IEEE FUSION</p>
    <h3><a href="https://doi.org/10.23919/FUSION67272.2026.11726709">Tracking Time-Varying Multipath Channels for Active Sonar Applications</a></h3>
    <p>Ashwani Koul, Gustaf Hendeby, and Isaac Skog</p>
    <p class="research-links"><a href="https://doi.org/10.23919/FUSION67272.2026.11726709">IEEE</a><a href="https://arxiv.org/abs/2602.15555">arXiv</a></p>
  </article>
  <article class="publication-item">
    <p class="publication-year">2025 · OCEANS</p>
    <h3><a href="https://ieeexplore.ieee.org/document/11245005">Performance Analysis of Communication Signals for Localization in Underwater Sensor Networks</a></h3>
    <p>Ashwani Koul, Gustaf Hendeby, and Isaac Skog</p>
  </article>
  <article class="publication-item">
    <p class="publication-year">2025 · IEEE FUSION</p>
    <h3><a href="https://ieeexplore.ieee.org/document/11124126">Long-Term Evolution-Based Time Synchronization in Distributed Sensor Networks</a></h3>
    <p>G. H. William Nordström, Magnus Malmström, Niclas Granström, Patrik Hedström, Ashwani Koul, and Gustaf Hendeby</p>
  </article>
</div>

<p class="more-research"><a href="/publications/">View all publications <span aria-hidden="true">→</span></a><a href="/cv/">Curriculum vitae <span aria-hidden="true">→</span></a></p>
