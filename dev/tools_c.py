# Developer tools (slugs 12-17)
TOOLS_C = [
dict(slug='json-formatter', name='JSON Formatter', cat='developer-tools',
 icon='<path d="M8 4c-2 0-3 1-3 3v2c0 1-1 3-2 3 1 0 2 2 2 3v2c0 2 1 3 3 3M16 4c2 0 3 1 3 3v2c0 1 1 3 2 3-1 0-2 2-2 3v2c0 2-1 3-3 3"/>',
 title='JSON Formatter & Validator – Beautify or Minify JSON | ToolNest',
 desc='Format, minify and validate JSON online. Get clear error messages with line and column. Copy the result. Runs in your browser.',
 short='Format, minify and validate JSON',
 kw='json format beautify minify validate pretty print parser',
 intro='Paste JSON to make it readable, compress it into one line or check whether it is valid. When something is wrong, the tool points to the line and column of the problem. Your data stays in your browser.',
 libs=[],
 ui='''<div class="field"><label for="in">JSON input</label><textarea id="in" rows="10" spellcheck="false" placeholder='{"name":"ToolNest","tools":22}'></textarea></div>
<div class="row">
 <div class="field" style="margin:0"><label for="ind" class="sr">Indentation</label><select id="ind"><option value="2">2 spaces</option><option value="4">4 spaces</option><option value="tab">Tab</option></select></div>
 <button class="btn" id="fmt" type="button">Format</button><button class="btn secondary" id="min" type="button">Minify</button><button class="btn secondary" id="val" type="button">Validate</button><button class="btn secondary" id="clr" type="button">Clear</button>
</div>
<p class="status" id="msg" role="status" hidden></p>
<div class="field"><label for="out">Output</label><textarea id="out" rows="10" readonly spellcheck="false"></textarea></div>
<div class="row"><button class="btn" id="cp" type="button" data-copy="out">Copy output</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
function parse(s){try{return{ok:true,v:JSON.parse(s)}}catch(e){var m=e.message,p=/position (\d+)/.exec(m);
 if(p&&!/line \d+/.test(m)){var pos=+p[1],b=s.slice(0,pos).split('\n');m+=' (line '+b.length+', column '+(b[b.length-1].length+1)+')'}return{ok:false,msg:m}}}
window.__parseJSON=parse;
function run(mode){var s=$('in').value;if(!s.trim()){T.status($('msg'),'Paste some JSON first.','err');$('out').value='';return}
 var r=parse(s);if(!r.ok){T.status($('msg'),'Invalid JSON: '+r.msg,'err');$('out').value='';return}
 if(mode==='val'){T.status($('msg'),'Valid JSON.','ok');return}
 var ind=$('ind').value==='tab'?'\t':+$('ind').value;
 $('out').value=mode==='min'?JSON.stringify(r.v):JSON.stringify(r.v,null,ind);T.status($('msg'),'Valid JSON.','ok')}
$('fmt').addEventListener('click',function(){run('fmt')});
$('min').addEventListener('click',function(){run('min')});
$('val').addEventListener('click',function(){run('val')});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();''',
 steps=['Paste your JSON into the input box.','Press Format to beautify, Minify to compress or Validate to check it.','If there is an error, read the message and fix the line and column it mentions.','Press Copy output.'],
 faqs=[('What does Validate check?','It checks that the text follows the JSON standard: double-quoted keys and strings, no trailing commas and no comments.'),
  ('Does it change my data?','No. Formatting only changes whitespace. Very large numbers beyond JavaScript precision may be rounded, as in any browser.'),
  ('Is my JSON uploaded?','No. Parsing happens locally in your browser.')],
 related=['base64-encoder-decoder','url-encoder-decoder','text-diff-checker']),

dict(slug='base64-encoder-decoder', name='Base64 Encoder / Decoder', cat='developer-tools',
 icon='<path d="m8 8-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>',
 title='Base64 Encoder & Decoder – Encode Text Online | ToolNest',
 desc='Encode text to Base64 or decode Base64 back to text. Supports UTF-8 and URL-safe Base64. Clear errors for invalid input.',
 short='Encode and decode Base64 text',
 kw='base64 encode decode utf-8 string binary',
 intro='Convert text to Base64 or turn a Base64 string back into readable text. Unicode characters such as accents and emoji are handled correctly. Nothing is sent to a server.',
 libs=[],
 ui='''<div class="field"><label for="in">Input</label><textarea id="in" rows="6" spellcheck="false"></textarea></div>
<label class="check"><input type="checkbox" id="safe"> URL-safe Base64 when encoding (uses - and _ without padding)</label>
<div class="row"><button class="btn" id="enc" type="button">Encode</button><button class="btn secondary" id="dec" type="button">Decode</button><button class="btn secondary" id="clr" type="button">Clear</button></div>
<p class="status" id="msg" role="status" hidden></p>
<div class="field"><label for="out">Result</label><textarea id="out" rows="6" readonly spellcheck="false"></textarea></div>
<div class="row"><button class="btn" id="cp" type="button" data-copy="out">Copy result</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
function enc(s,safe){var b=new TextEncoder().encode(s),bin='';for(var i=0;i<b.length;i++)bin+=String.fromCharCode(b[i]);var r=btoa(bin);
 return safe?r.replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''):r}
function dec(s){s=s.replace(/\s+/g,'').replace(/-/g,'+').replace(/_/g,'/');
 if(!/^[A-Za-z0-9+/]*={0,2}$/.test(s)||s.length%4===1)throw new Error('This is not valid Base64. Use only letters, numbers, + and /.');
 while(s.length%4)s+='=';var bin=atob(s),b=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i);
 try{return new TextDecoder('utf-8',{fatal:true}).decode(b)}catch(e){throw new Error('The decoded data is not valid UTF-8 text. It may be binary data such as an image.')}}
window.__b64={enc:enc,dec:dec};
$('enc').addEventListener('click',function(){var v=$('in').value;if(!v){T.status($('msg'),'Enter some text to encode.','err');return}
 T.status($('msg'),'');$('out').value=enc(v,$('safe').checked)});
$('dec').addEventListener('click',function(){var v=$('in').value;if(!v.trim()){T.status($('msg'),'Enter some Base64 to decode.','err');return}
 try{$('out').value=dec(v);T.status($('msg'),'')}catch(e){$('out').value='';T.status($('msg'),e.message,'err')}});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();''',
 steps=['Type or paste text (to encode) or a Base64 string (to decode).','Press Encode or Decode.','Copy the result with the Copy result button.'],
 faqs=[('Is Base64 encryption?','No. Base64 only changes how data is written. Anyone can decode it, so never use it to hide secrets.'),
  ('What is URL-safe Base64?','It replaces + and / with - and _ and drops the = padding so the text can be used safely in URLs. The decoder accepts both styles.'),
  ('Can I decode images or files?','This tool decodes to text only. Base64 that contains binary data will show an error.')],
 related=['url-encoder-decoder','json-formatter','uuid-generator']),

dict(slug='url-encoder-decoder', name='URL Encoder / Decoder', cat='developer-tools',
 icon='<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 title='URL Encoder & Decoder – Percent-Encode Text Online | ToolNest',
 desc='Encode or decode URL components with percent-encoding. Works with spaces, symbols and Unicode. Free, instant and private.',
 short='Percent-encode and decode URLs',
 kw='url encode decode percent encoding uri component query string',
 intro='Make text safe to use inside a web address, or turn a percent-encoded string back into readable text. Choose between encoding a single component or a whole URL.',
 libs=[],
 ui='''<div class="field"><label for="in">Input</label><textarea id="in" rows="5" spellcheck="false" placeholder="hello world & café"></textarea></div>
<div class="field"><label for="mode">Encoding method</label><select id="mode"><option value="comp">Component (encodeURIComponent) – for values and parameters</option><option value="full">Full URL (encodeURI) – keeps : / ? &amp; = #</option></select></div>
<div class="row"><button class="btn" id="enc" type="button">Encode</button><button class="btn secondary" id="dec" type="button">Decode</button><button class="btn secondary" id="clr" type="button">Clear</button></div>
<p class="status" id="msg" role="status" hidden></p>
<div class="field"><label for="out">Result</label><textarea id="out" rows="5" readonly spellcheck="false"></textarea></div>
<div class="row"><button class="btn" id="cp" type="button" data-copy="out">Copy result</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
function go(d){var v=$('in').value;if(!v){T.status($('msg'),'Enter some text first.','err');return}
 try{var full=$('mode').value==='full';$('out').value=d?(full?decodeURI(v):decodeURIComponent(v)):(full?encodeURI(v):encodeURIComponent(v));T.status($('msg'),'')}
 catch(e){$('out').value='';T.status($('msg'),d?'Could not decode: the text contains an invalid percent sequence such as a stray %.':'Could not encode: the text contains an unpaired surrogate character.','err')}}
$('enc').addEventListener('click',function(){go(false)});$('dec').addEventListener('click',function(){go(true)});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();''',
 steps=['Paste the text or URL into the input box.','Choose Component for values and parameters, or Full URL for a complete address.','Press Encode or Decode.','Copy the result.'],
 faqs=[('Which method should I use?','Use Component when encoding a single value, such as a search term in a query string. Use Full URL when you have a whole address and want to keep its structure.'),
  ('Why does decoding show an error?','A % sign must be followed by two hexadecimal digits. A lone % or an invalid sequence cannot be decoded.'),
  ('Does it handle non-English characters?','Yes. Characters are encoded as UTF-8, for example é becomes %C3%A9.')],
 related=['base64-encoder-decoder','json-formatter','qr-code-generator']),

dict(slug='uuid-generator', name='UUID Generator', cat='developer-tools',
 icon='<path d="M5 9h14M5 15h14M10 4 8 20M16 4l-2 16"/>',
 title='UUID Generator – Generate Random UUID v4 Online | ToolNest',
 desc='Generate one or many random version 4 UUIDs. Copy a single ID or the whole list. Uses your browser secure random generator.',
 short='Generate random UUID v4 identifiers',
 kw='uuid guid generator v4 random unique id identifier',
 intro='Create universally unique identifiers (UUID version 4) for databases, tests and APIs. Generate from 1 to 100 at a time and copy them individually or all together. Randomness comes from your browser secure generator.',
 libs=[],
 ui='''<div class="grid-2">
 <div class="field"><label for="n">How many UUIDs? (1–100)</label><input type="number" id="n" min="1" max="100" value="5" inputmode="numeric"></div>
 <div class="field"><span class="lbl">Format</span><label class="check"><input type="checkbox" id="up"> Uppercase</label><label class="check"><input type="checkbox" id="nh"> Remove hyphens</label></div>
</div>
<div class="row"><button class="btn" id="go" type="button">Generate</button><button class="btn secondary" id="all" type="button">Copy all</button></div>
<p class="status" id="msg" role="status" hidden></p>
<ul class="list" id="list" aria-live="polite"></ul>''',
 js=r'''(function(){var T=TN,$=T.$,cur=[];
function uuid(){var b=new Uint8Array(16);crypto.getRandomValues(b);b[6]=b[6]&15|64;b[8]=b[8]&63|128;
 var h=Array.prototype.map.call(b,function(x){return('0'+x.toString(16)).slice(-2)}).join('');
 return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20)}
window.__uuid=uuid;
function fmt(u){if($('nh').checked)u=u.replace(/-/g,'');return $('up').checked?u.toUpperCase():u}
function show(){var ul=$('list');ul.textContent='';cur.forEach(function(u){var li=document.createElement('li'),t=document.createElement('code');
 t.className='nm';t.textContent=fmt(u);var b=document.createElement('button');b.type='button';b.className='btn secondary small';b.textContent='Copy';
 b.addEventListener('click',function(){T.copy(fmt(u),b)});li.appendChild(t);li.appendChild(b);ul.appendChild(li)})}
function gen(){var n=Math.floor(+$('n').value);if(!(n>=1&&n<=100)){T.status($('msg'),'Enter a number from 1 to 100.','err');return}
 T.status($('msg'),'');cur=[];for(var i=0;i<n;i++)cur.push(uuid());show()}
$('go').addEventListener('click',gen);$('up').addEventListener('change',show);$('nh').addEventListener('change',show);
$('all').addEventListener('click',function(){if(cur.length)T.copy(cur.map(fmt).join('\n'),this)});
gen();
})();''',
 steps=['Enter how many UUIDs you need, from 1 to 100.','Optionally choose uppercase or remove the hyphens.','Press Generate.','Copy one UUID with its Copy button, or press Copy all.'],
 faqs=[('What is a UUID v4?','It is a 128-bit identifier made from random numbers, written as 36 characters like 123e4567-e89b-42d3-a456-426614174000. The 4 in the third group marks version 4.'),
  ('Can two UUIDs be the same?','The chance of a duplicate is so small that it is ignored in practice, even across billions of IDs.'),
  ('Are the UUIDs stored?','No. They are generated in your browser and disappear when you leave the page.')],
 related=['password-generator','base64-encoder-decoder','timestamp-converter']),

dict(slug='timestamp-converter', name='Timestamp Converter', cat='developer-tools',
 icon='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 title='Unix Timestamp Converter – Epoch to Date & Back | ToolNest',
 desc='Convert Unix timestamps in seconds or milliseconds to readable dates, and dates to timestamps. Shows UTC and your local timezone.',
 short='Convert Unix timestamps and dates',
 kw='unix timestamp epoch converter date time seconds milliseconds utc',
 intro='Turn a Unix timestamp into a human-readable date or convert a date and time into a timestamp. Seconds and milliseconds are supported, and results show both UTC and your local timezone.',
 libs=[],
 ui='''<p class="lbl">Your timezone: <strong id="tz">–</strong> · Current timestamp: <strong id="now">–</strong> <button class="btn secondary small" id="usenow" type="button">Use now</button></p>
<h2 style="margin-top:.5rem">Timestamp to date</h2>
<div class="grid-2">
 <div class="field"><label for="ts">Unix timestamp</label><input type="text" id="ts" inputmode="numeric" placeholder="1700000000" autocomplete="off"></div>
 <div class="field"><label for="unit">Unit</label><select id="unit"><option value="auto">Auto-detect</option><option value="s">Seconds</option><option value="ms">Milliseconds</option></select></div>
</div>
<p class="status" id="msg1" role="status" hidden></p>
<div class="kv" id="r1" hidden>
 <span class="lbl">UTC</span><code id="o_utc"></code><button class="btn secondary small" type="button" data-copy="o_utc">Copy</button>
 <span class="lbl">Local</span><code id="o_loc"></code><button class="btn secondary small" type="button" data-copy="o_loc">Copy</button>
 <span class="lbl">ISO 8601</span><code id="o_iso"></code><button class="btn secondary small" type="button" data-copy="o_iso">Copy</button>
</div>
<h2>Date to timestamp</h2>
<div class="grid-2">
 <div class="field"><label for="dt">Date and time</label><input type="datetime-local" id="dt" step="1"></div>
 <div class="field"><label for="zone">Interpret this time as</label><select id="zone"><option value="local">My local time</option><option value="utc">UTC</option></select></div>
</div>
<p class="status" id="msg2" role="status" hidden></p>
<div class="kv" id="r2" hidden>
 <span class="lbl">Seconds</span><code id="o_s"></code><button class="btn secondary small" type="button" data-copy="o_s">Copy</button>
 <span class="lbl">Milliseconds</span><code id="o_ms"></code><button class="btn secondary small" type="button" data-copy="o_ms">Copy</button>
</div>''',
 js=r'''(function(){var T=TN,$=T.$;
var tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'local',off=-new Date().getTimezoneOffset();
function offStr(d){var o=-d.getTimezoneOffset(),s=o<0?'-':'+';o=Math.abs(o);return'UTC'+s+('0'+Math.floor(o/60)).slice(-2)+':'+('0'+o%60).slice(-2)}
$('tz').textContent=tz+' ('+offStr(new Date())+')';
function tick(){$('now').textContent=Math.floor(Date.now()/1000)}tick();setInterval(tick,1000);
function toDate(v,unit){v=v.trim();if(!/^-?\d+$/.test(v))throw new Error('Enter a whole number, for example 1700000000.');
 var n=Number(v),ms=unit==='ms'?n:unit==='s'?n*1000:(Math.abs(n)>=1e11?n:n*1000),d=new Date(ms);
 if(isNaN(d.getTime()))throw new Error('That timestamp is outside the supported date range.');return{d:d,ms:ms}}
window.__tsToDate=toDate;
function a(){var v=$('ts').value;if(!v.trim()){$('r1').hidden=true;T.status($('msg1'),'');return}
 try{var r=toDate(v,$('unit').value),d=r.d;
  $('o_utc').textContent=d.toUTCString();
  $('o_loc').textContent=d.toLocaleString(undefined,{dateStyle:'full',timeStyle:'long'})+' ('+offStr(d)+', '+tz+')';
  $('o_iso').textContent=d.toISOString();$('r1').hidden=false;
  T.status($('msg1'),$('unit').value==='auto'?'Detected as '+(Math.abs(Number(v))>=1e11?'milliseconds':'seconds')+'.':'')}
 catch(e){$('r1').hidden=true;T.status($('msg1'),e.message,'err')}}
function fromParts(s,utc){var m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?$/.exec(s);if(!m)return null;
 var p=m.slice(1).map(function(x){return x===undefined?0:+x});
 return utc?Date.UTC(p[0],p[1]-1,p[2],p[3],p[4],p[5]):new Date(p[0],p[1]-1,p[2],p[3],p[4],p[5]).getTime()}
window.__fromParts=fromParts;
function b(){var v=$('dt').value;if(!v){$('r2').hidden=true;T.status($('msg2'),'');return}
 var ms=fromParts(v,$('zone').value==='utc');
 if(ms===null||isNaN(ms)){$('r2').hidden=true;T.status($('msg2'),'Enter a valid date and time.','err');return}
 T.status($('msg2'),'');$('o_s').textContent=Math.floor(ms/1000);$('o_ms').textContent=ms;$('r2').hidden=false}
['input','change'].forEach(function(e){$('ts').addEventListener(e,a);$('unit').addEventListener(e,a);$('dt').addEventListener(e,b);$('zone').addEventListener(e,b)});
$('usenow').addEventListener('click',function(){var n=new Date(),p=function(x){return('0'+x).slice(-2)};
 $('ts').value=Math.floor(n.getTime()/1000);$('unit').value='s';
 $('dt').value=n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate())+'T'+p(n.getHours())+':'+p(n.getMinutes())+':'+p(n.getSeconds());$('zone').value='local';a();b()});
})();''',
 steps=['Type a Unix timestamp. The tool detects seconds or milliseconds, or you can choose the unit.','Read the date in UTC, in your local timezone and in ISO 8601 format.','To go the other way, pick a date and time and say whether it is local time or UTC.','Copy the timestamp in seconds or milliseconds.'],
 faqs=[('What is a Unix timestamp?','It is the number of seconds that have passed since 1 January 1970 at 00:00:00 UTC. Many systems and APIs use it to store times.'),
  ('How does auto-detect work?','Values with 11 or more digits are treated as milliseconds, and shorter values as seconds. Choose the unit yourself if you need to be sure.'),
  ('Which timezone is used?','Your local timezone is read from your browser. Every result also shows UTC so there is no ambiguity.')],
 related=['uuid-generator','age-calculator','json-formatter']),

dict(slug='password-generator', name='Password Generator', cat='developer-tools',
 icon='<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 title='Password Generator – Create Strong Random Passwords | ToolNest',
 desc='Generate strong random passwords with your choice of length and characters. Uses crypto.getRandomValues. Never stored or sent anywhere.',
 short='Create strong random passwords',
 kw='password generator strong random secure symbols length',
 intro='Create a strong, random password in one click. Choose the length and the types of characters to include. Passwords are generated by your browser secure random number generator and are never stored or transmitted.',
 libs=[],
 ui='''<div class="field"><label for="pw">Your password</label><input type="text" id="pw" readonly autocomplete="off" spellcheck="false" style="font-family:ui-monospace,Menlo,Consolas,monospace;font-size:1.15rem"></div>
<div class="meter" aria-hidden="true"><i id="bar"></i></div>
<p class="lbl" id="strength" aria-live="polite">Strength: –</p>
<div class="row"><button class="btn" id="gen" type="button">Generate new</button><button class="btn secondary" id="cp" type="button" data-copy="pw">Copy password</button></div>
<div class="field"><label for="len">Length: <output id="lv">16</output> characters</label><input type="range" id="len" min="8" max="64" value="16"></div>
<div class="grid-2">
 <div><label class="check"><input type="checkbox" id="u" checked> Uppercase letters (A–Z)</label><label class="check"><input type="checkbox" id="l" checked> Lowercase letters (a–z)</label></div>
 <div><label class="check"><input type="checkbox" id="d" checked> Numbers (0–9)</label><label class="check"><input type="checkbox" id="s" checked> Symbols (!@#$…)</label></div>
</div>
<label class="check"><input type="checkbox" id="amb"> Avoid look-alike characters (O, 0, l, 1, I)</label>
<p class="status" id="msg" role="status" hidden></p>''',
 js=r'''(function(){var T=TN,$=T.$;
function rnd(n){var max=Math.floor(4294967296/n)*n,a=new Uint32Array(1);do{crypto.getRandomValues(a)}while(a[0]>=max);return a[0]%n}
function sets(amb){var strip=function(s){return amb?s.replace(/[O0lI1]/g,''):s};
 return{u:strip('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),l:strip('abcdefghijklmnopqrstuvwxyz'),d:strip('0123456789'),s:'!@#$%^&*()-_=+[]{};:,.?'}}
function make(len,opt,amb){var S=sets(amb),pools=[];['u','l','d','s'].forEach(function(k){if(opt[k])pools.push(S[k])});
 if(!pools.length)return null;var all=pools.join(''),out=[];
 pools.forEach(function(p){out.push(p[rnd(p.length)])});
 while(out.length<len)out.push(all[rnd(all.length)]);
 for(var i=out.length-1;i>0;i--){var j=rnd(i+1),t=out[i];out[i]=out[j];out[j]=t}
 return{pw:out.join(''),pool:all.length}}
window.__pw=make;
function gen(){var opt={u:$('u').checked,l:$('l').checked,d:$('d').checked,s:$('s').checked},len=+$('len').value;
 var r=make(len,opt,$('amb').checked);
 if(!r){$('pw').value='';$('bar').style.width='0';$('strength').textContent='Strength: –';T.status($('msg'),'Select at least one type of character.','err');return}
 T.status($('msg'),'');$('pw').value=r.pw;var bits=len*Math.log2(r.pool),lab,col,w;
 if(bits<40){lab='Weak';col='#B3261E';w=25}else if(bits<60){lab='Fair';col='#C77700';w=50}else if(bits<80){lab='Good';col='#4C9A2A';w=75}else{lab='Strong';col='#087653';w=100}
 $('bar').style.width=w+'%';$('bar').style.background=col;$('strength').textContent='Strength: '+lab+' (about '+Math.round(bits)+' bits of randomness)'}
$('gen').addEventListener('click',gen);$('len').addEventListener('input',function(){$('lv').textContent=this.value;gen()});
['u','l','d','s','amb'].forEach(function(id){$(id).addEventListener('change',gen)});gen();
})();''',
 steps=['Move the slider to choose the length. 16 or more characters is recommended.','Tick the character types you want to include.','Press Generate new until you are happy, then press Copy password.','Save it in a password manager. Do not reuse it on other sites.'],
 faqs=[('How is the password generated?','With crypto.getRandomValues(), the secure random number generator built into your browser. It is much stronger than Math.random().'),
  ('Do you store or see my passwords?','No. Passwords are created in your browser and are never saved, logged or sent anywhere.'),
  ('How long should a password be?','At least 14–16 characters with mixed character types is a good minimum. Longer is better, especially for important accounts.')],
 related=['uuid-generator','base64-encoder-decoder','word-counter']),
]
