import {readFileSync,writeFileSync} from 'fs';
import {feature,mesh} from 'topojson-client';
import {geoPath,geoTransverseMercator,geoConicConformal} from 'd3-geo';
const us=JSON.parse(readFileSync('node_modules/us-atlas/counties-10m.json'));
const geoms=us.objects.counties.geometries.filter(g=>g.id.startsWith('50'));
const obj={type:'GeometryCollection',geometries:geoms};
const fc=feature(us,obj);
const W=520,H=820;
const proj=geoTransverseMercator().rotate([72.5,-42.5]).fitExtent([[20,20],[W-20,H-20]],fc);
const path=geoPath(proj).digits(1);
const out={W,H,counties:fc.features.map(f=>({id:f.id,name:f.properties.name,d:path(f),c:path.centroid(f).map(v=>+v.toFixed(1))})),
 outline:path(mesh(us,obj,(a,b)=>a===b)),inner:path(mesh(us,obj,(a,b)=>a!==b)),
 pts:Object.fromEntries(Object.entries({johnson:[-72.6787,44.6359],burlington:[-73.2130,44.4775],respite:[-73.2150,44.4735],montpelier:[-72.5754,44.2601],rutland:[-72.9726,43.6106],brattleboro:[-72.5579,42.8509],stj:[-72.0151,44.4193],newport:[-72.2051,44.9364],morrisville:[-72.5982,44.5617],stalbans:[-73.0832,44.8109]}).map(([k,v])=>[k,proj(v).map(n=>+n.toFixed(1))]))};
writeFileSync('map.json',JSON.stringify(out));
console.log(out.counties.map(c=>c.name+' '+c.c).join('\n'),out.pts,out.outline.length,out.inner.length);
