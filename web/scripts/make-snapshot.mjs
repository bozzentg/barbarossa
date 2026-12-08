// Kopierer kanonisk seed (eller en /api/export-fil) til public/data/snapshot.json for statisk modus.
import { readFileSync, writeFileSync } from 'node:fs';
const src = process.argv[2] || '../data/seed/barbarossa_seed.json';
writeFileSync('public/data/snapshot.json', JSON.stringify(JSON.parse(readFileSync(src, 'utf8'))));
console.log('snapshot fra', src);
