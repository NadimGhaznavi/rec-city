---
title: "Explore the model"
lang: en
locale: en-US
language_name: English
translation_key: rec-city-model
permalink: /pages/model/
---
{% include proposal.html %}

**Why does a delivery leave the yard count unchanged?** The bin left the yard when the driver picked it up. At delivery, it moves from the truck to the customer. Counting it out of the yard again would leave the next driver a bin short on paper.

[![The driver drops off one of three bins. Two stay on board, one reaches the site and the yard count stays the same.]({{ '/pages/images/handover.svg' | relative_url }})]({{ '/pages/images/handover.svg' | relative_url }})

## The work behind the picture

We used the Unified Process to follow one delivery from the questions people ask to the results they can check. Open a question to see the rule behind it.

<details>
  <summary>Use cases · What can each person do?</summary>
  <p><strong>Driver.</strong> Select pickup or drop-off, choose the bin type and take a photo. Confirm the proposed stop or correct it. The confirmation shows what changed and the remaining load of that type.</p>
  <p><strong>Yard manager.</strong> Compare available stock by type at Nebo and Strathearne. A bin on a truck is already out of yard stock, even if its destination changes.</p>
  <p><strong>Bin manager.</strong> Select a stop to see its quantities and earlier movements. Open a delivery photo to check the driver, time and location. The yard view alone doesn’t expose customer photos.</p>
</details>
<details>
  <summary>Domain · What counts as a bin location?</summary>
  <p>A yard, customer site or driver can hold bins. A <strong>holding</strong> is the quantity of one type in one place or with one driver. A six-yard fill bin and a six-yard front-end bin count separately.</p>
  <p>For each type, add the units at both yards, the units at customer sites and the units in transit. A pickup or delivery moves one unit between those groups and keeps the total constant.</p>
  <p>The count answers “How many are here?” A photo records a handover. Identical bins have no individual tracking number.</p>
</details>
<details>
  <summary>Analysis · What if the customer turns a bin away?</summary>
  <p>The driver keeps the bin. There’s no drop-off to record, no new delivery photo and no increase at that site. The driver can deliver it elsewhere or check it back in at either yard.</p>
  <p>By contrast, if the customer accepts a bin and asks for it back later, that’s two movements. Both photographs belong in the site’s history.</p>
</details>
<details>
  <summary>Design · How do the three views agree?</summary>
  <p>The driver confirms one movement. Its photo and the two changed quantities stay together. The yard list and the map read the same inventory on their next refresh.</p>
  <p>A stop keeps its identity even if the phone gives slightly different readings. One marker groups all the bin types there. When the last unit leaves, the marker disappears and the history stays available in the stop list.</p>
</details>
<details>
  <summary>Acceptance · How do we know the counts add up?</summary>
  <p>Start with three bins of the same type. Load all three, deliver two and bring one back. Look for one unit back at Nebo, two at customer sites, none on the truck and six photos. The declined stop should have no new entry.</p>
  <p>The working prototype reproduced those results in a local exercise with three signed-in views and sample images. The next check uses a phone in the field.</p>
</details>

[Follow a load]({{ '/pages/trip/' | relative_url }}){: .btn}
[Field trial plan]({{ '/pages/trial/' | relative_url }}){: .btn}

[Back to overview]({{ '/' | relative_url }})
