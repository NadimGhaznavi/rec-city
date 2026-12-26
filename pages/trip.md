---
title: "Three bins leave Nebo"
lang: en
locale: en-US
language_name: English
translation_key: rec-city-trip
permalink: /pages/trip/
---
{% include proposal.html %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="anonymous">
<script defer src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin="anonymous"></script>
<script defer src="{{ '/pages/trip.js' | relative_url }}"></script>

Follow three 20-yard roll-offs on a single flatbed. This example uses fictional customers and counts only the three bins on this trip.

<div class="journey">
  <div>
    <div aria-live="polite" aria-atomic="true">
      <span class="trip-step" id="progress">Sample trip</span>
      <h2 id="event">Ready to load</h2>
      <p id="story">Three roll-offs are waiting at the yard. The truck is empty.</p>
      <dl class="ledger">
        <div><dt>Nebo</dt><dd>3</dd></div>
        <div><dt>On board</dt><dd>0</dd></div>
        <div><dt>Lakeview</dt><dd>0</dd></div>
        <div><dt>Orchard</dt><dd>0</dd></div>
        <div><dt>Mill</dt><dd>0</dd></div>
        <div><dt>Photos</dt><dd>0</dd></div>
      </dl>
    </div>
    <div class="trip-controls" hidden>
      <button class="btn" type="button" id="back" disabled>Back</button>
      <button class="btn" type="button" id="next">Load the truck →</button>
    </div>
  </div>
  <div>
    <div id="trip-map" hidden role="region" aria-label="Occupied stops on the example trip"></div>
    <p id="map-note" class="hint">The table below shows each handover.</p>
  </div>
</div>

<details open id="trip-summary">
  <summary>All stops and counts</summary>
  <table>
    <thead><tr><th>Step</th><th>Nebo</th><th>On board</th><th>Lakeview</th><th>Orchard</th><th>Mill</th><th>Photos</th></tr></thead>
    <tbody>
      <tr><th>Ready to load</th><td>3</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
      <tr><th>Pickup at Nebo</th><td>0</td><td>3</td><td>0</td><td>0</td><td>0</td><td>3</td></tr>
      <tr><th>Delivery to Lakeview</th><td>0</td><td>2</td><td>1</td><td>0</td><td>0</td><td>4</td></tr>
      <tr><th>Delivery to Orchard</th><td>0</td><td>1</td><td>1</td><td>1</td><td>0</td><td>5</td></tr>
      <tr><th>Mill declines delivery</th><td>0</td><td>1</td><td>1</td><td>1</td><td>0</td><td>5</td></tr>
      <tr><th>Return to Nebo</th><td>1</td><td>0</td><td>1</td><td>1</td><td>0</td><td>6</td></tr>
    </tbody>
  </table>
</details>

## What the office can tell

Two customers have one bin each. One bin is back at Nebo. The six photos cover three pickups, two deliveries and one return. The visit to Mill left no delivery record because the bin stayed on the truck.

[Explore the model]({{ '/pages/model/' | relative_url }}){: .btn}
[Back to overview]({{ '/' | relative_url }})
