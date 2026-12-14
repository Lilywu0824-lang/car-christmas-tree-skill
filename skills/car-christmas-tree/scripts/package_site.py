#!/usr/bin/env python3
"""Check common static references, reject escaping symlinks, then create a ZIP."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

def package(source, output, allow_remote=False):
    source=source.resolve(); output=output.resolve()
    if not (source/'index.html').is_file(): raise ValueError('Missing index.html')
    if output==source or source in output.parents: raise ValueError('Output ZIP must be outside the site directory')
    files=[]; warnings=[]
    for p in sorted(source.rglob('*')):
        if p.is_symlink(): raise ValueError('Symlink not allowed: '+str(p.relative_to(source)))
        if not p.is_file(): continue
        rel=p.relative_to(source)
        if any(x in {'.git','node_modules','__pycache__'} for x in rel.parts) or p.name in {'.env','.DS_Store'} or p.suffix in {'.pem','.key'}:
            raise ValueError('Remove private/build file before packaging: '+str(rel))
        if p.suffix in {'.html','.css','.js','.mjs'}:
            text=p.read_text(encoding='utf-8')
            # Actual static attributes and CSS URLs; comments/license links are not dependency signals.
            urls=re.findall(r'(?:src|href)\s*=\s*[\'\"]([^\'\"]+)',text,re.I)+re.findall(r'url\(\s*[\'\"]?([^\s\)\'\"]+)',text)
            for url in urls:
                if url.startswith(('https://','http://','//')):
                    warnings.append(str(rel)+': remote reference '+url); continue
                if url.startswith(('data:','blob:','#','mailto:','javascript:')): continue
                part=unquote(urlsplit(url).path)
                if not part: continue
                target=(source/part.lstrip('/') if part.startswith('/') else p.parent/part).resolve()
                if target!=source and source not in target.parents: raise ValueError('Reference outside site: '+url)
                if not target.exists(): raise ValueError(str(rel)+': missing '+url)
        files.append(p)
    if warnings and not allow_remote: raise ValueError('Remote references found (review or use --allow-remote):\n'+'\n'.join(warnings))
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED) as z:
        for p in files:z.write(p,p.relative_to(source))
    with zipfile.ZipFile(output) as z:
        if z.testzip():raise ValueError('ZIP integrity check failed')
    return {'files':len(files),'bytes':output.stat().st_size,'sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'warnings':warnings,'note':'Does not validate dynamic JS fetches, licensing, or real offline/camera behavior.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('site',type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--allow-remote',action='store_true');a=p.parse_args()
    try: print(json.dumps(package(a.site,a.out,a.allow_remote),ensure_ascii=False,indent=2))
    except (ValueError,OSError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':main()
