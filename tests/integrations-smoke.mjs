import assert from "node:assert/strict";
import {readFileSync, readdirSync} from "node:fs";
import {resolve} from "node:path";
import {createRequire} from "node:module";
import {pathToFileURL} from "node:url";
import vm from "node:vm";
const out=resolve(process.argv[2]??"dist-integrations");
const require=createRequire(resolve(out,"package.json"));
const React=require("react");
const {renderToStaticMarkup}=require("react-dom/server");
const {createSSRApp,h}=require("vue");
const {renderToString}=require("@vue/server-renderer");
const load=(p)=>import(pathToFileURL(resolve(out,p)).href);
for (const framework of ["react","vue"]) {
  const meta=JSON.parse(readFileSync(resolve(out,framework,"package.json")));
  assert.equal(meta.sideEffects,false);
  for(const style of ["line","filled"]){
    const files=readdirSync(resolve(out,framework,style));
    assert.equal(files.filter(n=>n.endsWith(".js")).length,10000);
    assert.equal(files.filter(n=>n.endsWith(".d.ts")).length,10000);
    const {default:Home}=await load(framework+"/"+style+"/home.js");
    const props={size:32,color:"red",strokeWidth:2,"aria-label":"home"};
    const html=framework==="react"?renderToStaticMarkup(React.createElement(Home,props)):
      await renderToString(createSSRApp({render:()=>h(Home,props)}));
    assert.match(html,/width="32"/);assert.match(html,/height="32"/);
    assert.match(html,/aria-label="home"/);assert.match(html,/viewBox="0 0 24 24"/);
    if(style==="line"){assert.match(html,/stroke="currentColor"/);assert.match(html,/stroke-width="2"/)}
    else{assert.match(html,/fill="currentColor"/);assert.match(html,/fill-rule="evenodd"/)}
  }
}
const ui=readFileSync(resolve(out,"figma/ui.html"),"utf8");
const catalog=JSON.parse(ui.split("const catalog=")[1].split(";\nconst q=")[0]);
assert.equal(catalog.length,10000);
let imported, notification;
const figma={showUI(){},ui:{},viewport:{center:{x:0,y:0},scrollAndZoomIntoView(){}},currentPage:{selection:[]},createNodeFromSvg(svg){imported=svg;return {width:24,height:24}},notify(s){notification=s}};
vm.runInNewContext(readFileSync(resolve(out,"figma/code.js"),"utf8"),{figma,__html__:""});
const home=catalog.find(r=>r[0]==="home");
figma.ui.onmessage({type:"insert",name:"home",style:"filled",svg:home[2]});
assert.match(imported,/#111111/);assert.equal(figma.currentPage.selection[0].name,"jhuicon / home / filled");
figma.ui.onmessage({type:"insert",name:"home",style:"line",svg:"<svg><script/></svg>"});
assert.equal(notification,"Invalid icon");
console.log("React/Vue SSR, output inventories, and Figma import/mock safety checks passed");
