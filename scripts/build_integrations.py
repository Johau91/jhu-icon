"""Build React/Vue packages and an offline Figma plugin from the MIT SVG source."""
import argparse
import json
import re
import shutil
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
STYLES = ("line", "filled")
NS = "{http://www.w3.org/2000/svg}"
REACT_ATTRS = {
    "stroke-width": "strokeWidth", "stroke-linecap": "strokeLinecap",
    "stroke-linejoin": "strokeLinejoin", "fill-rule": "fillRule",
    "clip-rule": "clipRule",
}

def js(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":"))

def symbol(name):
    return "Icon" + "".join(part[0].upper() + part[1:] for part in name.split("-"))

def attrs(elem, framework):
    return {REACT_ATTRS.get(k, k) if framework == "react" else k: v
            for k, v in elem.attrib.items() if k != "xmlns"}

def node(elem, framework):
    args = [js(elem.tag.removeprefix(NS)), js(attrs(elem, framework))]
    children = [node(c, framework) for c in elem]
    if framework == "vue":
        return "h(" + ",".join(args + ["[" + ",".join(children) + "]"]) + ")"
    return "h(" + ",".join(args + children) + ")"

def package(out, framework, sources, version):
    target = out / framework
    target.mkdir()
    shutil.copy(ROOT / "LICENSE", target)
    exports = {".": {"types": "./index.d.ts", "import": "./index.js"}}
    barrel, types = [], []
    peer = {"react": ">=18 <21"} if framework == "react" else {"vue": ">=3.3 <4"}
    for style in STYLES:
        (target / style).mkdir()
        exports["./" + style + "/*"] = {"types": "./" + style + "/*.d.ts", "import": "./" + style + "/*.js"}
        for name, svg in sources[style].items():
            root = ET.fromstring(svg)
            comp = symbol(name)
            public = comp + ("Filled" if style == "filled" else "")
            entry = target / style / (name + ".js")
            base = attrs(root, framework)
            base["xmlns"] = "http://www.w3.org/2000/svg"
            c = [node(e, framework) for e in root]
            if framework == "react":
                content = ('import {createElement as h,forwardRef} from "react";\n'
                  f'export const {comp}=forwardRef(function {comp}({{size=24,color="currentColor",strokeWidth,...props}},ref){{'
                  f'return h("svg",{{...{js(base)},width:size,height:size,color,'
                  + ('strokeWidth:strokeWidth??1.75,' if style == "line" else '')
                  + '..PLACEHOLDER'
                  + '},' + ','.join(c) + ');});\n').replace('..PLACEHOLDER','...props,ref')
                decl = ('import type { ForwardRefExoticComponent, SVGProps, RefAttributes } from "react";\n'
                  f'export declare const {comp}: ForwardRefExoticComponent<Omit<SVGProps<SVGSVGElement>, "ref"> & {{size?: number | string}} & RefAttributes<SVGSVGElement>>;\n')
            else:
                content = ('import {h,defineComponent} from "vue";\n'
                  f'export const {comp}=defineComponent({{name:"{comp}",inheritAttrs:false,'
                  'props:{size:{type:[Number,String],default:24},color:{type:String,default:"currentColor"},strokeWidth:{type:[Number,String]}},'
                  'setup(p,{attrs}){return ()=>h("svg",{...'+js(base)+',width:p.size,height:p.size,color:p.color,'
                  + ('"stroke-width":p.strokeWidth??1.75,' if style == "line" else '')
                  + '...attrs},[' + ','.join(c) + ']);}});\n')
                decl = ('import type { DefineComponent } from "vue";\n'
                    f'export declare const {comp}: DefineComponent<{{size?: number | string; color?: string; strokeWidth?: number | string}}>;\n')
            entry.write_text(content+f'export default {comp};\n')
            entry.with_suffix(".d.ts").write_text(decl+f"export default {comp};\n")
            export = f'export {{ {comp} as {public} }} from "./{style}/{name}.js";\n'
            barrel.append(export)
            types.append(export)
    (target/"index.js").write_text("".join(barrel))
    (target/"index.d.ts").write_text("".join(types))
    (target/"package.json").write_text(json.dumps({
        "name": f"@jhuicon/{framework}", "version": version, "private": True,
        "description":"jhuicon MIT SVG icons for "+framework,
        "type":"module","license":"MIT","sideEffects":False,
        "main":"./index.js","types":"./index.d.ts","exports":exports,
        "peerDependencies":peer,"files":["line","filled","index.js","index.d.ts","LICENSE","README.md"],
        "repository":{"type":"git","url":"https://github.com/Johau91/jhu-icon.git"},
    }, indent=2)+"\n")
    (target/"README.md").write_text(f"# jhuicon {framework}\n\n10,000 icons, both styles. MIT. Install the locally built tarball until the package name is secured and published. Prefer subpath imports for fast builds. See the repository integration guide.\n")

def figma(out, sources, figma_id):
    target = out/"figma"
    target.mkdir()
    shutil.copy(ROOT/"LICENSE",target)
    shutil.copy(ROOT/"integrations/figma/code.js",target)
    template=(ROOT/"integrations/figma/ui.html").read_text()
    data = [[name,sources["line"][name],sources["filled"][name]] for name in sources["line"]]
    # Data is from the checked, local SVGs, never remote markup.
    (target/"ui.html").write_text(template.replace("/*__CATALOG__*/",js(data).replace("<","\\u003c")))
    manifest={"name":"jhuicon","id":figma_id or "REPLACE_WITH_FIGMA_DEVELOPMENT_PLUGIN_ID",
              "api":"1.0.0","main":"code.js","ui":"ui.html","editorType":["figma"],
              "networkAccess":{"allowedDomains":["none"]},"documentAccess":"dynamic-page"}
    (target/("manifest.json" if figma_id else "manifest.template.json")).write_text(json.dumps(manifest,indent=2)+"\n")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"dist-integrations")
    p.add_argument("--version",default="0.1.0")
    p.add_argument("--figma-id",help="ID provided by Figma when you create a development plugin")
    args=p.parse_args()
    sources={s:{f.stem:f.read_text() for f in sorted((ROOT/s).glob("*.svg"))} for s in STYLES}
    if not sources["line"] or sources["line"].keys()!=sources["filled"].keys():
        raise SystemExit("Icon names must match across both styles")
    symbols=[symbol(n) for n in sources["line"]]
    # Check collisions both within a style and across barrel aliases.
    named=symbols+[n+"Filled" for n in symbols]
    if len(set(named))!=len(named):
        raise SystemExit("Duplicate component names; add explicit aliases before generating.")
    args.out.mkdir(parents=True,exist_ok=True)
    for sub in ("react","vue","figma"):
        if (args.out/sub).exists(): raise SystemExit(f"Output exists: {args.out/sub}; choose a fresh output directory")
    for framework in ("react","vue"): package(args.out,framework,sources,args.version)
    figma(args.out,sources,args.figma_id)
    print(f"Built React and Vue ({len(symbols)*2:,} components each) and offline Figma catalog.")
if __name__=="__main__":main()
