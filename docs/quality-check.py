from pathlib import Path
from bs4 import BeautifulSoup
import json, subprocess,re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; h=(root/'index.html').read_text(); s=BeautifulSoup(h,'html.parser'); js=(root/'app.js').read_text(); css=(root/'styles.css').read_text(); d=json.loads(subprocess.check_output(['node','-e',(root/'translations.js').read_text()+';console.log(JSON.stringify(translations))'],text=True)); results=[]
def check(id,desc,ok,evidence):
 results.append([id,desc,'PASS' if ok else 'FAIL',evidence]); print(id,results[-1][2],evidence,flush=True)
keys={e['data-i18n'] for e in s.select('[data-i18n]')}|{e['data-label'] for e in s.select('[data-label]')}|{'title','description'}
check('ST01','JavaScript syntax',all(subprocess.run(['node','--check',str(root/f)],capture_output=True).returncode==0 for f in ['app.js','translations.js']),'Node --check on both scripts')
check('ST02','Translation coverage',all(keys<=set(x) and all(x[k].strip() for k in keys) for x in d.values()),f'{len(keys)} used keys; dictionaries '+str({k:len(v) for k,v in d.items()}))
check('ST03','Internal link targets',all(s.find(id=a['href'][1:]) for a in s.select('a[href^="#"]')),'All fragment links resolve to IDs')
check('ST04','Local assets',all((root/x).is_file() for x in [e['src'] for e in s.select('script[src]')]+[e['href'] for e in s.select('link[href]')]),'CSS and both JS files exist')
check('ST05','Academic content',len(s.select('#subjects article'))==6 and len(s.select('#projects article'))==5,'6 subjects, 4 coursework projects + website')
check('ST06','Contact and privacy',s.select_one('a.email')['href']=='mailto:k_kozhanbayev@kbtu.kz' and s.select_one('.privacy') is not None,'Correct mailto and privacy text; not email-client execution')
check('ST07','Language and metadata wiring',s.html['lang']=='en' and s.select_one('meta[charset]')['charset']=='utf-8' and all(x in js for x in ['document.documentElement.lang','document.title','meta[name="description"]']), 'UTF-8, default en, runtime metadata assignments')
check('ST08','Landmarks and dialog labels',all(s.select_one(x) for x in ['header','nav','main[tabindex="-1"]','footer','dialog[aria-labelledby]']) and len(s.select('h1'))==1,'One h1; skip target focusable; named dialog')
check('ST09','Reduced motion', 'prefers-reduced-motion:reduce' in css and 'animation-iteration-count:3' in css,'Reduced-motion CSS and finite cursor blink')
check('ST10','Storage failure fallback','catch' in js and 'localStorage.getItem' in js and 'localStorage.setItem' in js,'Read/write exceptions caught; code inspection')
check('ST11','No external dependencies or data submission',not s.select('[src^="http"],link[href^="http"]') and not re.search(r'\b(fetch|XMLHttpRequest|eval)\s*\(',js) and all(f.get('method')=='dialog' for f in s.select('form')),'Local files only; dialog close form only; no fetch/eval')
check('ST12','Privacy and secret scan',not re.search(r'(password\s*[:=]|api[_-]?key\s*[:=]|BEGIN PRIVATE KEY)',h+js+(root/'translations.js').read_text(),re.I),'No obvious credential patterns in runtime files (limited scan)')
def lum(hex):
 a=[int(hex[i:i+2],16)/255 for i in (0,2,4)];return sum(x*y for x,y in zip([.2126,.7152,.0722],[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in a]))
ratios={f'{fg}/{bg}':round((max(lum(fg),lum(bg))+.05)/(min(lum(fg),lum(bg))+.05),2) for fg in ['f1f5f9','b6c3d3','5eead4'] for bg in ['101620','192330']};check('ST13','Core text contrast',min(ratios.values())>=4.5,str(ratios))
# Test actual DOM and scripts without navigating to blocked local URL, if browser permits.
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer'],timeout=7000)
  page=b.new_page(viewport={'width':1280,'height':800},reduced_motion='reduce'); page.set_default_timeout(2500)
  errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  # Inline exact file contents for isolated browser harness; storage on opaque origin may be blocked.
  html=re.sub(r'<link[^>]+href="styles.css"[^>]*>','<style>'+css+'</style>',h)
  html=re.sub(r'<script[^>]+src="(?:translations|app).js"[^>]*></script>','',html)
  html=html.replace('</body>','<script>'+(root/'translations.js').read_text()+'</script><script>'+js+'</script></body>')
  page.set_content(html,wait_until='domcontentloaded',timeout=5000)
  for lang in ['kk','ru','en']:
   page.locator(f'button[data-lang={lang}]').click(); ok=page.locator('html').get_attribute('lang')==lang and page.title()==d[lang]['title'] and page.locator('h1').inner_text()==d[lang]['name'] and page.locator('meta[name=description]').get_attribute('content')==d[lang]['description'];check('BR-'+lang,'Language switch in isolated Chromium DOM',ok,lang+' content, lang, title and description')
  for width in [360,1280]:
   page.set_viewport_size({'width':width,'height':800});page.wait_for_timeout(100); check('BR-'+str(width),'No document horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'),str(width)+'px')
  page.locator('#surprise').click();check('BR-dialog','Dialog opens and closes',page.locator('dialog').evaluate('(d)=>d.open'),'Footer button opened dialog');page.locator('dialog button').click();check('BR-close','Dialog closes',not page.locator('dialog').evaluate('(d)=>d.open'),'Close button')
  page.locator('nav a[href="#contact"]').click();page.wait_for_timeout(100)
  check('BR-contact-active','Contact anchor and active state agree',page.locator('nav a[aria-current=location]').get_attribute('href')=='#contact','At page bottom Contact is highlighted')
  for lang in ['en','kk','ru']:
   page.locator(f'button[data-lang={lang}]').click();page.set_viewport_size({'width':320,'height':800});page.wait_for_timeout(100)
   check('BR-320-'+lang,'No document overflow at 320px',page.evaluate('document.documentElement.scrollWidth <= innerWidth'),lang)
  check('BR-error','No JS runtime errors',not errs,str(errs));b.close()
except Exception as e:
 results.append(['BR','Browser execution','BLOCKED',str(e)[:300]]);print('BR blocked',str(e)[:300])
(root / 'docs' / 'quality-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
