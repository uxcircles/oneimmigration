/* One Immigration Solutions map: MapLibre + OpenFreeMap vector tiles in the logo's colours.
   Walking routes come from routing.openstreetmap.de and are baked into #map-data. */
(() => {
  const C = {
    land: '#f2f5f8',
    building: '#e1e7ee',
    buildingLine: '#d0d8e2',
    park: '#dde9dc',
    water: '#bcd8ee',
    road: '#ffffff',
    roadCase: '#d5dde6',
    major: '#ffffff',
    majorCase: '#bcc7d3',
    rail: '#9aa6b2',
    label: '#33414f',
    labelSoft: '#5c6b79',
    halo: '#f2f5f8',
    route: '#1b6aa8',
    ring: '#3498db',
  };
  const name = ['coalesce', ['get', 'name:en'], ['get', 'name_en'], ['get', 'name']];
  const width = (a, b, c) => ['interpolate', ['exponential', 1.6], ['zoom'], 13, a, 16, b, 18, c];
  const major = ['match', ['get', 'class'], ['motorway', 'trunk', 'primary', 'secondary'], true, false];
  const minor = ['match', ['get', 'class'], ['tertiary', 'minor', 'service', 'street', 'residential', 'path', 'pedestrian'], true, false];

  const style = {
    version: 8,
    glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
    sources: { omt: { type: 'vector', url: 'https://tiles.openfreemap.org/planet' } },
    layers: [
      { id: 'land', type: 'background', paint: { 'background-color': C.land } },
      { id: 'park', type: 'fill', source: 'omt', 'source-layer': 'park', paint: { 'fill-color': C.park } },
      { id: 'green', type: 'fill', source: 'omt', 'source-layer': 'landuse', filter: ['match', ['get', 'class'], ['park', 'grass', 'cemetery', 'pitch', 'playground'], true, false], paint: { 'fill-color': C.park } },
      { id: 'water', type: 'fill', source: 'omt', 'source-layer': 'water', paint: { 'fill-color': C.water } },
      { id: 'building', type: 'fill', source: 'omt', 'source-layer': 'building', minzoom: 13, paint: { 'fill-color': C.building, 'fill-outline-color': C.buildingLine } },
      { id: 'rail', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: ['match', ['get', 'class'], ['rail', 'transit'], true, false], paint: { 'line-color': C.rail, 'line-width': 1.4, 'line-dasharray': [3, 2] } },
      { id: 'road-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: minor, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.roadCase, 'line-width': width(1.5, 6, 20) } },
      { id: 'major-case', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: major, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.majorCase, 'line-width': width(3, 10, 30) } },
      { id: 'road', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: minor, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.road, 'line-width': width(1, 4.5, 17) } },
      { id: 'major', type: 'line', source: 'omt', 'source-layer': 'transportation', filter: major, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.major, 'line-width': width(2, 8, 27) } },
      { id: 'road-label', type: 'symbol', source: 'omt', 'source-layer': 'transportation_name', minzoom: 15, layout: { 'symbol-placement': 'line', 'text-field': name, 'text-font': ['Noto Sans Regular'], 'text-size': 12 }, paint: { 'text-color': C.labelSoft, 'text-halo-color': C.halo, 'text-halo-width': 1.4 } },
      { id: 'water-label', type: 'symbol', source: 'omt', 'source-layer': 'water_name', layout: { 'text-field': name, 'text-font': ['Noto Sans Italic'], 'text-size': 13, 'text-letter-spacing': 0.1 }, paint: { 'text-color': '#3f6d92', 'text-halo-color': C.water, 'text-halo-width': 1 } },
    ],
  };

  const el = (html, cls) => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; return d; };

  // the logo ring, drawn on the ground around the office
  const ring = (c, metres) => {
    const pts = []; const lat = c[1] * Math.PI / 180;
    for (let i = 0; i <= 96; i += 1) {
      const a = (i / 96) * 2 * Math.PI;
      pts.push([c[0] + (metres * Math.cos(a)) / (111320 * Math.cos(lat)), c[1] + (metres * Math.sin(a)) / 110540]);
    }
    return { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: pts } };
  };

  window.oiMap = (box) => {
    const data = JSON.parse(document.getElementById('map-data').textContent);
    const { maplibregl } = window;
    const holder = document.createElement('div');
    holder.className = 'mapbox';
    box.appendChild(holder);
    const phone = () => window.matchMedia('(max-width: 860px)').matches;
    const hero = box.classList.contains('hero-map');
    const map = new maplibregl.Map({
      container: holder, style, center: data.home, zoom: 16, maxZoom: 18, minZoom: 12,
      dragRotate: false, pitchWithRotate: false, cooperativeGestures: true, attributionControl: { compact: true },
    });
    map.touchZoomRotate.disableRotation();
    if (!phone()) map.addControl(new maplibregl.NavigationControl({ showCompass: false }), hero ? 'bottom-right' : 'top-left');

    const bounds = new maplibregl.LngLatBounds(data.home, data.home);
    data.routes.forEach((r) => r.coords.forEach((c) => bounds.extend(c)));
    bounds.extend([data.home[0] - 0.0016, data.home[1] - 0.001]).extend([data.home[0] + 0.0016, data.home[1] + 0.001]);
    const pad = () => {
      if (phone()) return { top: 40, bottom: 50, left: 30, right: 110 };
      if (hero) {
        const panel = document.querySelector('.hero-panel');
        const left = panel ? Math.min(panel.getBoundingClientRect().right - box.getBoundingClientRect().left + 60, box.clientWidth * 0.62) : 80;
        return { top: 80, bottom: 60, left, right: 170 };
      }
      return { top: 60, bottom: 50, left: 50, right: 150 };
    };
    const fit = () => map.fitBounds(bounds, { padding: pad(), duration: 0, maxZoom: 16.4 });
    fit();
    let touched = false;
    map.on('dragstart', () => { touched = true; });
    map.on('zoomstart', (e) => { if (e.originalEvent) touched = true; });
    window.addEventListener('resize', () => { if (!touched) fit(); });
    if ('ResizeObserver' in window) new ResizeObserver(() => { if (!touched) { map.resize(); fit(); } }).observe(box);

    map.on('load', () => {
      if (!touched) { map.resize(); fit(); }
      box.classList.add('is-live');
      if (phone()) box.querySelectorAll('.maplibregl-compact-show').forEach((a) => a.classList.remove('maplibregl-compact-show'));
      map.addSource('ring', { type: 'geojson', data: ring(data.home, 70) });
      map.addLayer({ id: 'ring', type: 'line', source: 'ring', paint: { 'line-color': C.ring, 'line-width': ['interpolate', ['linear'], ['zoom'], 14, 4, 17, 12], 'line-opacity': 0.9 } });
      const fc = { type: 'FeatureCollection', features: data.routes.map((r) => ({ type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: r.coords } })) };
      map.addSource('routes', { type: 'geojson', data: fc });
      map.addLayer({ id: 'route', type: 'line', source: 'routes', layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': C.route, 'line-width': 3.5, 'line-dasharray': [1.2, 1.4] } }, 'ring');
    });

    data.routes.forEach((r) => {
      if (r.id === 'subway') return; // shown in the pin label: it is 50 m away
      new maplibregl.Marker({ element: el(`<span class="dot"></span><span class="t">${r.name}<b>${r.min} ${data.min}</b></span>`, 'map-stn'), anchor: 'left', offset: [-8, 0] })
        .setLngLat(r.coords[0]).addTo(map);
    });
    const sub = data.routes.find((r) => r.id === 'subway');
    if (sub) {
      new maplibregl.Marker({ element: el(`<span class="sdot" aria-hidden="true"></span><span class="t">${sub.name}<b>${sub.min} ${data.min}</b></span>`, 'map-sub'), anchor: 'left', offset: [-9, 0] })
        .setLngLat(sub.coords[0]).addTo(map);
    }
    new maplibregl.Marker({ element: el(`<img src="${data.mark}" alt="" width="44" height="44"><span class="pin-label">${data.label}</span>`, 'map-pin'), anchor: 'center' })
      .setLngLat(data.home).addTo(map);
    return map;
  };
})();
