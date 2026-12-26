# RecCity proposal · First release review

A Recycle City reviewer can decide whether to try bin tracking by following a delivery from the yard to the office. The owner requested a brief public proposal, an optional Unified Process model and an online-only field trial plan. The working application stays separate.

| Reader goal | Design and evidence |
| --- | --- |
| Understand the offer | The [overview](../../index.md) introduces the three roles. Original project artwork shows a roll-off and location pin. Each guide has a return link. |
| Walk through one trip | [Six steps](../../pages/trip.md) drive the [walkthrough](../../pages/trip.js). The table remains available without scripts. Leaflet 1.9.4 shows illustrative occupied stops, with OpenStreetMap attribution. A declined delivery changes neither counts nor photos. |
| Explore the reasoning | The [model](../../pages/model.md) links the driver's input to the confirmation, yard count and stop history. Those are the four arrows in the [editable view](../../diagrams/handover.en.svg). The BMForge graphics composer embeds the public logo and landscape. |
| Distinguish evidence from plans | The [trial](../../pages/trial.md) separates a local prototype exercise from the proposed phone test. The proposal collects no field data and links to no application. |

## Kapok · Candidate review

First release from the initial README and license. The [configuration](../../_config.yml) and [workflow](../../.github/workflows/jekyll-gh-pages.yml) target GitHub Pages on main. The [release script](../../scripts/new-release.sh) follows the static BMTheme convention. An annotated tag and changelog identify the release. There is no installable application here.

- Run [site checks](../../tests/test_site.py) with Python, PyYAML and unittest discovery under tests. Check the delivery identity and routes independently of the expected trip counts. Check the script syntax with Node.
- In Chrome, follow every page at phone and desktop widths. Use Enter to open a model question, step through the trip, compare the pins, restart and step back. Block the Leaflet download and check that the counts still advance.
- Run [the release rehearsal](../../tests/rehearse.sh) with Bash. Its file-only remote and synthetic history test rejection of missing and stale evidence as well as tag, branch and changelog results.

On the working tree based on 95966d8, the three site tests and the release rehearsal passed. The local HTML preview using the theme stylesheet passed at 390, 768, 1080 and 1440 pixels. It covered the keyboard and map fallback cases above. These checks serve different purposes. No earlier tests were retired.

After publication the operator must check the actual GitHub build and deployment, HTTPS, navigation, images, counter identity and the trip on the configured hostname. The preview cannot establish those results.
