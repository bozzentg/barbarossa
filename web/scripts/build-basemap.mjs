// Bygger kompakt grunnkart (TopoJSON) fra Natural Earth (public domain).
// Krever: npm i --no-save mapshaper  (ikke en fast avhengighet – grunnkartet ligger ferdig i public/data/basemap.json)
// Bruk: node scripts/build-basemap.mjs <mappe med ne_*.geojson>
import mapshaper from 'mapshaper';
const src = process.argv[2] || '../../geodl';
const bbox = '8,40.5,50.5,72.5';
const cmd = [
  `-i ${src}/ne_50m_land.geojson ${src}/ne_50m_lakes.geojson ${src}/ne_10m_rivers_lake_centerlines.geojson ${src}/ne_50m_admin_0_countries.geojson combine-files`,
  `-rename-layers land,lakes,rivers,countries`,
  `-clip bbox=${bbox} target=*`,
  `-filter 'scalerank <= 7' target=rivers`,
  `-filter-fields name target=rivers`,
  `-filter-fields target=land,lakes`,
  `-filter-fields NAME target=countries`,
  `-innerlines target=countries + name=borders`,
  `-simplify 35% keep-shapes`,
  `-o format=topojson quantization=1e5 public/data/basemap.json target=land,lakes,rivers,borders`
].join(' ');
await mapshaper.runCommands(cmd);
console.log('ok');
