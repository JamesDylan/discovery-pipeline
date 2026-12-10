#!/usr/bin/env node
// Build one self-contained HTML deck from a Claude Slides deck source folder.
//
// Lives in each run's 06_playback/tools/ folder, so it works wherever the run is.
// Usage, from the 06_playback folder:
//   node tools/build-slides-deck.mjs output/deck output/playback-deck.html
//
// <deck-dir> holds the Slides artifact's own files, as they are published:
//   deck.json            the index (title, order, faces)
//   slides/<id>.html     one <section> per slide, speaker notes in <aside>
// Fonts are embedded so the deck works offline. For each face in deck.json "faces", the script
// looks for <face-key>.woff2 in <deck-dir>/fonts/, then in fonts/ next to this script, then in the
// workspace's _shared/fonts/ (e.g. heading.woff2, body.woff2), where a deck style keeps its fonts.
// A face with no file falls back to its Google Fonts link.
//
// The output opens in any browser: arrow keys / space to move, N for speaker notes,
// F for full screen. Print (Cmd+P, landscape, no margins) gives one slide per page if a PDF is needed.
// No dependencies.

import { readFileSync, writeFileSync, existsSync } from "node:fs"
import { join, resolve, dirname } from "node:path"
import { fileURLToPath } from "node:url"

const [, , deckDirArg, outArg] = process.argv
if (!deckDirArg || !outArg) {
  console.error("Usage: node tools/build-slides-deck.mjs <deck-dir> <out.html>")
  process.exit(1)
}
const deckDir = resolve(deckDirArg)
const deck = JSON.parse(readFileSync(join(deckDir, "deck.json"), "utf8"))
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")

// Fonts: embed a local woff2 per face when present, else link Google Fonts.
const fontCss = []
const fontLinks = []
const here = dirname(fileURLToPath(import.meta.url))
// The workspace root is the nearest folder above this script that holds _shared/; a run may sit at any depth.
let sharedFonts = null
for (let d = here; d !== dirname(d); d = dirname(d)) {
  if (existsSync(join(d, "_shared"))) { sharedFonts = join(d, "_shared", "fonts"); break }
}
for (const [key, face] of Object.entries(deck.faces ?? {})) {
  const file = [join(deckDir, "fonts", `${key}.woff2`), join(here, "fonts", `${key}.woff2`),
    sharedFonts && join(sharedFonts, `${key}.woff2`)].filter(Boolean).find(existsSync)
  if (file) {
    const b64 = readFileSync(file).toString("base64")
    fontCss.push(
      `@font-face{font-family:"${face.family}";src:url(data:font/woff2;base64,${b64}) format("woff2");font-weight:100 900;font-display:block}`,
    )
  } else if (face.href) {
    fontLinks.push(`<link rel="stylesheet" href="${esc(face.href)}">`)
  }
}

// x-shape arrows → inline SVG. Other Slides-only tags are left as-is (they render as nothing).
const arrowSvg = (style) => {
  const fill = (style.match(/background:\s*([^;]+)/) || [])[1] || "#9DB3D9"
  const w = (style.match(/width:\s*(\d+)px/) || [])[1] || 48
  const h = (style.match(/height:\s*(\d+)px/) || [])[1] || 28
  return `<svg width="${w}" height="${h}" viewBox="0 0 10 6" preserveAspectRatio="none" style="flex:none" aria-hidden="true"><path d="M0 1.8H6V0L10 3 6 6V4.2H0Z" fill="${fill.trim()}"/></svg>`
}

const order = deck.order ?? []
const slides = order.map((id, i) => {
  const path = join(deckDir, "slides", `${id}.html`)
  if (!existsSync(path)) throw new Error(`Missing slide file: slides/${id}.html`)
  let html = readFileSync(path, "utf8").trim()
  html = html.replace(/<x-shape[^>]*kind="arrow-right"[^>]*style="([^"]*)"[^>]*><\/x-shape>/g, (_, st) => arrowSvg(st))
  const notes = (html.match(/<aside>([\s\S]*?)<\/aside>/) || [])[1] || ""
  html = html.replace(/<aside>[\s\S]*?<\/aside>/, "")
  html = html.replace(/<section /, `<section data-index="${i}" data-notes="${esc(notes.trim())}" `)
  return `<div class="slide">${html}</div>`
})

const out = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(deck.title || "Deck")}</title>
${fontLinks.join("\n")}
<style>
${fontCss.join("\n")}
*{box-sizing:border-box;margin:0}
html,body{height:100%;background:#0E1626;overflow:hidden;font-family:system-ui,Arial,sans-serif}
#stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
#frame{width:1920px;height:1080px;position:relative;transform-origin:center center;flex:none}
.slide{position:absolute;inset:0;display:none}
.slide.on{display:block}
section{position:relative;width:1920px;height:1080px;overflow:hidden}
section div:not([style*="display"]){display:flex;flex-direction:column}
h1,h2,h3,p,li{font-weight:inherit}
h1{font-size:96px;font-weight:600;line-height:1.1}h2{font-size:64px;font-weight:600;line-height:1.15}
h3{font-size:44px;font-weight:600;line-height:1.2}p{font-size:32px;line-height:1.4}
hr{border:0;width:100%}
table{border-collapse:collapse;width:100%}
th,td{padding:.35em .6em;text-align:left;vertical-align:top;border-bottom:1px solid #C5D3EA;line-height:1.35}
th{font-weight:700}
#bar{position:fixed;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:center;padding:8px 16px;font:14px/1.4 system-ui,Arial,sans-serif;color:#9DB3D9;opacity:.0;transition:opacity .2s}
body:hover #bar{opacity:1}
#bar button{background:none;border:1px solid #3E66AE;color:#D6E2F5;border-radius:6px;padding:4px 10px;font:inherit;cursor:pointer}
#notes{position:fixed;left:16px;right:16px;bottom:48px;max-height:30vh;overflow:auto;background:#F7F9FC;color:#1B2333;border-radius:10px;padding:16px 20px;font:18px/1.5 system-ui,Arial,sans-serif;display:none;box-shadow:0 8px 32px rgba(0,0,0,.4)}
body.shownotes #notes{display:block}
@media print{
  @page{size:1920px 1080px;margin:0}
  html,body{height:auto;overflow:visible;background:none}
  #stage{position:static;display:block}
  #frame{transform:none!important;width:auto;height:auto}
  .slide{display:block!important;position:relative;page-break-after:always;break-after:page}
  #bar,#notes{display:none!important}
}
</style>
</head>
<body>
<div id="stage"><div id="frame">
${slides.join("\n")}
</div></div>
<div id="notes"></div>
<div id="bar"><span id="count"></span><span>← → move · N notes · F full screen · print for PDF</span><span><button id="prev">Prev</button> <button id="next">Next</button></span></div>
<script>
(function(){
  var s=[].slice.call(document.querySelectorAll(".slide")),i=0,frame=document.getElementById("frame");
  var h=parseInt((location.hash||"").slice(1),10); if(h>0&&h<=s.length) i=h-1;
  function fit(){var k=Math.min(innerWidth/1920,innerHeight/1080);frame.style.transform="scale("+k+")"}
  function show(n){i=Math.max(0,Math.min(s.length-1,n));s.forEach(function(e,j){e.classList.toggle("on",j===i)});
    document.getElementById("count").textContent=(i+1)+" / "+s.length;
    document.getElementById("notes").textContent=s[i].firstElementChild.getAttribute("data-notes")||"No notes for this slide.";
    history.replaceState(null,"","#"+(i+1))}
  addEventListener("resize",fit);
  addEventListener("hashchange",function(){var n=parseInt(location.hash.slice(1),10);if(n>0&&n-1!==i)show(n-1)});
  addEventListener("keydown",function(e){
    if(e.key==="ArrowRight"||e.key==="PageDown"||e.key===" ")show(i+1);
    else if(e.key==="ArrowLeft"||e.key==="PageUp")show(i-1);
    else if(e.key==="Home")show(0); else if(e.key==="End")show(s.length-1);
    else if(e.key==="n"||e.key==="N")document.body.classList.toggle("shownotes");
    else if(e.key==="f"||e.key==="F"){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
  });
  document.getElementById("prev").onclick=function(){show(i-1)};
  document.getElementById("next").onclick=function(){show(i+1)};
  fit();show(i);
})();
</script>
</body>
</html>
`
writeFileSync(resolve(outArg), out)
console.log(`Built ${order.length} slides → ${outArg}`)
