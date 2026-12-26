// A scripted example. The visible table is also the source for the stepper.
(() => {
  const byId = id => document.getElementById(id);
  const rows = document.querySelectorAll('#trip-summary tbody tr');
  const totals = document.querySelectorAll('.ledger dd');
  const notes = [
    byId('story').textContent,
    'The driver photographs each pickup. All three bins move from yard stock to the driver’s load.',
    'The first customer takes one. The office can now open the delivery photo. Neither yard count changes.',
    'A second customer takes one. The driver has one left to deliver.',
    'The bin stays on board. Compare this step with the last one. The visit adds no photo and changes no count.',
    'The driver unloads the last bin and takes the sixth photo. All three bins are accounted for.'
  ];
  const actions = ['Load the truck', 'Deliver to Lakeview', 'Deliver to Orchard',
                   'Visit Mill', 'Return to Nebo', 'Start again'];
  let step = 0;
  let refreshMap;
  function show(index) {
    step = index;
    const cells = rows[index].cells;
    byId('progress').textContent = 'Sample trip · ' + (step + 1) + ' of ' + rows.length;
    byId('event').textContent = cells[0].textContent;
    byId('story').textContent = notes[step];
    totals.forEach((total, i) => { total.textContent = cells[i + 1].textContent; });
    byId('back').disabled = step === 0;
    byId('next').textContent = actions[step] + ' →';
    if (refreshMap) refreshMap();
  }
  byId('back').onclick = () => show(step - 1);
  byId('next').onclick = () => show((step + 1) % rows.length);
  byId('trip-summary').open = false;
  document.querySelector('.trip-controls').hidden = false;
  show(0);

  // BMForge visualization · Leaflet 1.9.4. Only this guide uses a map.
  const host = byId('trip-map');
  const note = byId('map-note');
  note.textContent = 'Map unavailable. Follow the counts or open the full table.';
  if (!window.L || !document.querySelector('link[href*="leaflet.css"]').sheet) return;
  const stops = [
    {field: 0, point: [43.18, -79.84]},
    {field: 2, point: [43.22, -79.71]},
    {field: 3, point: [43.19, -79.56]}
  ];
  host.hidden = false;
  const map = L.map(host, {scrollWheelZoom: false});
  const frame = () => map.fitBounds(stops.map(stop => stop.point), {padding: [42, 45], maxZoom: 12});
  frame();
  map.on('resize', frame);
  note.textContent = 'Pins count bins at occupied stops. Select one for its name. Bins on board count separately.';
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).on('tileerror', () => {
    note.textContent = 'Base map unavailable. The stop counts are still shown.';
  }).addTo(map);
  const pins = L.layerGroup().addTo(map);
  refreshMap = () => {
    pins.clearLayers();
    for (const {field, point} of stops) {
      const count = Number(totals[field].textContent);
      if (!count) continue;
      const label = totals[field].previousElementSibling.textContent + ' · ' + count;
      const text = document.createElement('span');
      text.textContent = label;
      const icon = L.divIcon({className: 'count-pin', html: String(count), iconSize: [36, 36]});
      L.marker(point, {icon, title: label}).addTo(pins).bindPopup(text);
    }
  };
  refreshMap();
})();
