# Text tools (slugs 8-11)
TOOLS_B = [
dict(slug='word-counter', name='Word Counter', cat='text-tools',
 icon='<path d="M4 6h16M4 12h16M4 18h9"/>',
 title='Word Counter – Count Words, Characters & Sentences | ToolNest',
 desc='Count words, characters, sentences and paragraphs as you type. Free online word counter with reading time and one-click copy.',
 short='Count words, characters and sentences',
 kw='word count characters sentences paragraphs length essay',
 intro='Type or paste your text to see the number of words, characters, sentences and paragraphs update instantly. Useful for essays, social posts, meta descriptions and anything with a length limit.',
 libs=[],
 ui='''<div class="field"><label for="txt">Your text</label><textarea id="txt" class="prose" rows="9" placeholder="Type or paste your text here…"></textarea></div>
<div class="stats">
 <div class="stat big"><span>Words</span><strong id="w">0</strong></div>
 <div class="stat"><span>Characters</span><strong id="c">0</strong></div>
 <div class="stat"><span>Characters (no spaces)</span><strong id="cn">0</strong></div>
 <div class="stat"><span>Sentences</span><strong id="s">0</strong></div>
 <div class="stat"><span>Paragraphs</span><strong id="p">0</strong></div>
 <div class="stat"><span>Reading time</span><strong id="r">0 sec</strong></div>
</div>
<div class="row"><button class="btn" id="cp" type="button" data-copy="txt">Copy text</button><button class="btn secondary" id="clr" type="button">Clear</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
function count(t){var words=(t.match(/\S+/g)||[]).length,
 sent=t.split(/[.!?…]+(?:\s|$)/).filter(function(x){return x.trim()}).length,
 para=t.split(/\n\s*\n/).filter(function(x){return x.trim()}).length;
 return{w:words,c:Array.from(t).length,cn:Array.from(t.replace(/\s/g,'')).length,s:sent,p:para}}
window.__count=count;
function upd(){var r=count($('txt').value);$('w').textContent=r.w;$('c').textContent=r.c;$('cn').textContent=r.cn;$('s').textContent=r.s;$('p').textContent=r.p;
 var sec=Math.round(r.w/238*60);$('r').textContent=sec<60?sec+' sec':Math.round(sec/60)+' min'}
$('txt').addEventListener('input',upd);
$('clr').addEventListener('click',function(){$('txt').value='';upd();$('txt').focus()});upd();
})();''',
 steps=['Type or paste your text into the box.','Read the counts. They update as you type.','Press Copy text to copy it, or Clear to start over.'],
 faqs=[('How are words counted?','A word is any group of characters separated by spaces or line breaks.'),
  ('How is reading time estimated?','It assumes an average adult reading speed of about 238 words per minute.'),
  ('Is my text saved or sent anywhere?','No. The counting happens in your browser and nothing is stored or uploaded.')],
 related=['case-converter','text-diff-checker','qr-code-generator']),

dict(slug='case-converter', name='Case Converter', cat='text-tools',
 icon='<path d="M3 18 8 6l5 12M5 14h6M15 18v-6a3 3 0 0 1 6 0v6M15 15h6"/>',
 title='Case Converter – UPPERCASE, lowercase, Title Case | ToolNest',
 desc='Convert text to UPPERCASE, lowercase, Title Case or Sentence case in one click. Free online case converter with copy button.',
 short='UPPERCASE, lowercase, Title and Sentence case',
 kw='uppercase lowercase title case sentence capitalize text convert',
 intro='Change the capitalisation of any text in a single click. Choose uppercase, lowercase, title case or sentence case, then copy the result. Handy for headings, emails and cleaning up text typed with caps lock on.',
 libs=[],
 ui='''<div class="field"><label for="in">Your text</label><textarea id="in" class="prose" rows="6" placeholder="Type or paste your text here…"></textarea></div>
<div class="row" role="group" aria-label="Choose a case">
 <button class="btn secondary" type="button" data-mode="upper">UPPERCASE</button>
 <button class="btn secondary" type="button" data-mode="lower">lowercase</button>
 <button class="btn secondary" type="button" data-mode="title">Title Case</button>
 <button class="btn secondary" type="button" data-mode="sentence">Sentence case</button>
</div>
<div class="field"><label for="out">Result</label><textarea id="out" class="prose" rows="6" readonly></textarea></div>
<p class="status" id="msg" role="status" hidden></p>
<div class="row"><button class="btn" id="cp" type="button" data-copy="out">Copy result</button><button class="btn secondary" id="clr" type="button">Clear</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
function conv(t,m){
 if(m==='upper')return t.toUpperCase();
 if(m==='lower')return t.toLowerCase();
 if(m==='title')return t.toLowerCase().replace(/(^|[\s\-—–(\["“])(\p{L})/gu,function(_,a,b){return a+b.toUpperCase()});
 return t.toLowerCase().replace(/(^|[.!?…]\s+|\n\s*)(\p{L})/gu,function(_,a,b){return a+b.toUpperCase()})}
window.__conv=conv;
document.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){
 var v=$('in').value;if(!v.trim()){T.status($('msg'),'Enter some text first.','err');$('in').focus();return}
 T.status($('msg'),'');$('out').value=conv(v,b.dataset.mode)})});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();''',
 steps=['Type or paste your text into the first box.','Press UPPERCASE, lowercase, Title Case or Sentence case.','Press Copy result to copy the converted text.'],
 faqs=[('What is the difference between Title Case and Sentence case?','Title Case capitalises the first letter of every word. Sentence case capitalises only the first letter of each sentence.'),
  ('Does it work with accented letters?','Yes. Accented and non-English letters are converted correctly in modern browsers.'),
  ('Are small words like "of" kept lowercase in Title Case?','No. This tool capitalises every word for predictability. Edit small words by hand if your style guide requires it.')],
 related=['word-counter','text-diff-checker','url-encoder-decoder']),

dict(slug='text-diff-checker', name='Text Diff Checker', cat='text-tools',
 icon='<path d="M8 3v12M8 15l-3-3M8 15l3-3M16 21V9m0 0-3 3m3-3 3 3"/>',
 title='Text Diff Checker – Compare Two Texts Online | ToolNest',
 desc='Compare two pieces of text and see added and removed content highlighted. Compare by line or by word. Free and private.',
 short='Compare two texts and see the changes',
 kw='diff compare text difference changes lines words',
 intro='Paste an original text and a changed text to see exactly what was added and removed. Compare line by line or word by word. The comparison runs in your browser and nothing is uploaded.',
 libs=[],
 ui='''<div class="grid-2">
 <div class="field"><label for="a">Original text</label><textarea id="a" rows="9" spellcheck="false"></textarea></div>
 <div class="field"><label for="b">Changed text</label><textarea id="b" rows="9" spellcheck="false"></textarea></div>
</div>
<div class="row"><div class="field" style="margin:0"><label for="mode" class="sr">Compare by</label><select id="mode"><option value="line">Compare by line</option><option value="word">Compare by word</option></select></div>
 <button class="btn" id="go" type="button">Compare</button><button class="btn secondary" id="clr" type="button">Clear</button></div>
<p class="status" id="msg" role="status" hidden></p>
<div id="res" hidden>
 <div class="stats"><div class="stat"><span>Added</span><strong id="na">0</strong></div><div class="stat"><span>Removed</span><strong id="nr">0</strong></div></div>
 <div class="lbl">Result: <ins style="background:#CFF1DE;text-decoration:none;padding:0 4px">added</ins> <del style="background:#FAD4D0;padding:0 4px">removed</del></div>
 <div class="diff" id="diff" aria-live="polite"></div>
 <textarea id="plain" class="sr" tabindex="-1" aria-hidden="true"></textarea>
 <div class="row"><button class="btn" id="cp" type="button" data-copy="plain">Copy result</button></div>
</div>''',
 js=r'''(function(){var T=TN,$=T.$;
function diff(a,b){var s=0;while(s<a.length&&s<b.length&&a[s]===b[s])s++;
 var ea=a.length,eb=b.length;while(ea>s&&eb>s&&a[ea-1]===b[eb-1]){ea--;eb--}
 var A=a.slice(s,ea),B=b.slice(s,eb),n=A.length,m=B.length;if(n*m>16000000)return null;
 var w=m+1,L=new Uint32Array((n+1)*w),i,j;
 for(i=n-1;i>=0;i--)for(j=m-1;j>=0;j--)L[i*w+j]=A[i]===B[j]?L[(i+1)*w+j+1]+1:Math.max(L[(i+1)*w+j],L[i*w+j+1]);
 var out=[];for(i=0;i<s;i++)out.push({t:'=',v:a[i]});
 i=0;j=0;while(i<n&&j<m){if(A[i]===B[j]){out.push({t:'=',v:A[i]});i++;j++}else if(L[(i+1)*w+j]>=L[i*w+j+1])out.push({t:'-',v:A[i++]});else out.push({t:'+',v:B[j++]})}
 while(i<n)out.push({t:'-',v:A[i++]});while(j<m)out.push({t:'+',v:B[j++]});
 for(var k=ea;k<a.length;k++)out.push({t:'=',v:a[k]});return out}
window.__diff=diff;
$('go').addEventListener('click',function(){
 var A=$('a').value,B=$('b').value,mode=$('mode').value;
 if(!A&&!B){T.status($('msg'),'Enter text in at least one of the boxes.','err');$('res').hidden=true;return}
 var ta,tb;if(mode==='line'){ta=A.split('\n');tb=B.split('\n')}else{ta=A.split(/(\s+)/).filter(Boolean);tb=B.split(/(\s+)/).filter(Boolean)}
 var ops=diff(ta,tb);
 if(!ops){T.status($('msg'),'These texts are too large to compare. Try comparing by line or use shorter texts.','err');$('res').hidden=true;return}
 var box=$('diff'),plain=[],add=0,rem=0;box.textContent='';
 ops.forEach(function(o){var el;
  if(mode==='line'){el=document.createElement('span');el.className='ln'+(o.t==='+'?' add':o.t==='-'?' del':'');el.textContent=(o.t==='='?'  ':o.t+' ')+o.v;plain.push((o.t==='='?'  ':o.t+' ')+o.v)}
  else{if(o.t==='='){el=document.createTextNode(o.v);plain.push(o.v)}else{el=document.createElement(o.t==='+'?'ins':'del');el.textContent=o.v;if(/\S/.test(o.v))plain.push(o.t==='+'?'{+'+o.v+'+}':'[-'+o.v+'-]');else plain.push(o.v)}}
  if(o.t==='+'&&(mode==='line'||/\S/.test(o.v)))add++;if(o.t==='-'&&(mode==='line'||/\S/.test(o.v)))rem++;
  box.appendChild(el)});
 $('plain').value=plain.join(mode==='line'?'\n':'');$('na').textContent=add;$('nr').textContent=rem;$('res').hidden=false;
 T.status($('msg'),add+rem===0?'The two texts are identical.':'','ok')});
$('clr').addEventListener('click',function(){$('a').value='';$('b').value='';$('res').hidden=true;T.status($('msg'),'');$('a').focus()});
})();''',
 steps=['Paste the original text on the left and the changed text on the right.','Choose Compare by line or Compare by word.','Press Compare. Green is added text and red is removed text.','Press Copy result to copy a plain-text version of the differences.'],
 faqs=[('When should I compare by word?','Use word mode for prose, where a small edit inside a long line matters. Use line mode for code, lists and configuration files.'),
  ('What does the copied result look like?','Line mode marks lines with + or -. Word mode wraps added words in {+ +} and removed words in [- -].'),
  ('Is there a size limit?','Very large texts that differ widely may be too heavy for your browser. The tool tells you if that happens.')],
 related=['word-counter','case-converter','json-formatter']),

dict(slug='qr-code-generator', name='QR Code Generator', cat='text-tools',
 icon='<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v1M14 21h3M21 18v3h-2"/>',
 title='QR Code Generator – Create QR Codes Free (PNG) | ToolNest',
 desc='Create a QR code for any link or text and download it as a PNG. Choose the size and error correction. Free, no sign-up, no watermark.',
 short='Create a QR code for a link or text',
 kw='qr code generator create make url link text png download',
 intro='Turn a web address or any text into a QR code you can download as a PNG. Pick the size and the level of error correction. The code is generated in your browser, so what you type stays private.',
 libs=['qrcode.js'],
 ui='''<div class="field"><label for="txt">Text or URL</label><textarea id="txt" rows="3" class="prose" placeholder="https://example.com"></textarea></div>
<div class="grid-2">
 <div class="field"><label for="size">Image size</label><select id="size"><option value="256">256 × 256 px</option><option value="512" selected>512 × 512 px</option><option value="1024">1024 × 1024 px</option><option value="2048">2048 × 2048 px</option></select></div>
 <div class="field"><label for="ec">Error correction</label><select id="ec"><option value="L">Low (smallest code)</option><option value="M" selected>Medium</option><option value="Q">Quartile</option><option value="H">High (most durable)</option></select></div>
</div>
<p class="status" id="msg" role="status" hidden></p>
<div id="res" hidden>
 <div class="preview"><canvas id="cv" aria-label="Generated QR code" role="img"></canvas></div>
 <div class="row"><button class="btn" id="dl" type="button">Download PNG</button></div>
</div>
<p class="lbl" id="empty">Enter some text or a link above to generate your QR code.</p>''',
 js=r'''(function(){var T=TN,$=T.$;
if(qrcode.stringToBytesFuncs&&qrcode.stringToBytesFuncs['UTF-8'])qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];
function draw(){var v=$('txt').value;
 if(!v.trim()){$('res').hidden=true;$('empty').hidden=false;T.status($('msg'),'');return}
 $('empty').hidden=true;var qr;
 try{qr=qrcode(0,$('ec').value);qr.addData(v);qr.make()}
 catch(e){$('res').hidden=true;T.status($('msg'),'This text is too long for a QR code at this error-correction level. Shorten it or choose Low.','err');return}
 T.status($('msg'),'');var n=qr.getModuleCount(),size=+$('size').value,q=4,tot=n+q*2,cv=$('cv'),x;
 cv.width=size;cv.height=size;x=cv.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,size,size);x.fillStyle='#000';
 for(var r=0;r<n;r++)for(var c=0;c<n;c++)if(qr.isDark(r,c)){
  var x0=Math.floor((c+q)*size/tot),x1=Math.floor((c+q+1)*size/tot),y0=Math.floor((r+q)*size/tot),y1=Math.floor((r+q+1)*size/tot);
  x.fillRect(x0,y0,x1-x0,y1-y0)}
 $('res').hidden=false}
['input','change'].forEach(function(e){$('txt').addEventListener(e,draw);$('size').addEventListener(e,draw);$('ec').addEventListener(e,draw)});
$('dl').addEventListener('click',async function(){var b=await T.toBlob($('cv'),'image/png');if(b)T.download(b,'qr-code.png')});
})();''',
 steps=['Type or paste a link or text into the box.','Choose the image size. Larger sizes are better for printing.','Pick the error correction. Higher levels still scan if the code is slightly damaged, but look denser.','Press Download PNG.'],
 faqs=[('Do the QR codes expire?','No. The code contains your text directly and works as long as that content is valid. Links keep working only while the web page exists.'),
  ('Which size should I download?','512 px suits screens. Use 1024 px or 2048 px for print so the code stays sharp.'),
  ('Is the QR code tracked?','No. The code points straight to your text or link. ToolNest does not add redirects or tracking.')],
 related=['qr-code-reader','url-encoder-decoder','word-counter']),
]
