# Calculators and converters (slugs 18-22)
TOOLS_D = [
dict(slug='age-calculator', name='Age Calculator', cat='calculators',
 icon='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 title='Age Calculator – Exact Age in Years, Months & Days | ToolNest',
 desc='Enter a date of birth to find your exact age in years, months and days, plus total days lived and days until your next birthday.',
 short='Exact age in years, months and days',
 kw='age calculator birthday date of birth years months days',
 intro='Find out exactly how old someone is. Enter a date of birth and see the age in years, months and days, the total number of days lived and the countdown to the next birthday.',
 libs=[],
 ui='''<div class="grid-2">
 <div class="field"><label for="dob">Date of birth</label><input type="date" id="dob" min="1900-01-01"></div>
 <div class="field"><label for="on">Age on this date (default: today)</label><input type="date" id="on"></div>
</div>
<div class="row"><button class="btn" id="go" type="button">Calculate age</button><button class="btn secondary" id="clr" type="button">Reset</button></div>
<p class="status" id="msg" role="status" hidden></p>
<div id="res" hidden>
 <div class="stats">
  <div class="stat big"><span>Years</span><strong id="y">0</strong></div><div class="stat big"><span>Months</span><strong id="m">0</strong></div><div class="stat big"><span>Days</span><strong id="d">0</strong></div>
 </div>
 <div class="stats">
  <div class="stat"><span>Total months</span><strong id="tm">0</strong></div><div class="stat"><span>Total weeks</span><strong id="tw">0</strong></div><div class="stat"><span>Total days</span><strong id="td">0</strong></div><div class="stat"><span>Next birthday</span><strong id="nb">–</strong></div>
 </div>
</div>''',
 js=r'''(function(){var T=TN,$=T.$;
function parts(s){var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s);if(!m)return null;var y=+m[1],mo=+m[2],d=+m[3],t=new Date(y,mo-1,d);
 if(t.getFullYear()!==y||t.getMonth()!==mo-1||t.getDate()!==d)return null;return{y:y,m:mo,d:d}}
function dim(y,m){return new Date(y,m,0).getDate()}
function age(f,t){var mo=(t.y-f.y)*12+(t.m-f.m);if(t.d<f.d)mo--;
 var ay=f.y+Math.floor((f.m-1+mo)/12),am=(f.m-1+mo)%12+1,ad=Math.min(f.d,dim(ay,am));
 var days=Math.round((Date.UTC(t.y,t.m-1,t.d)-Date.UTC(ay,am-1,ad))/864e5),
 total=Math.round((Date.UTC(t.y,t.m-1,t.d)-Date.UTC(f.y,f.m-1,f.d))/864e5),b=new Date(t.y,t.m-1,t.d);
 var nx=new Date(t.y,f.m-1,f.d);if(nx<b)nx=new Date(t.y+1,f.m-1,f.d);
 return{y:Math.floor(mo/12),m:mo%12,d:days,tm:mo,tw:Math.floor(total/7),td:total,next:Math.round((nx-b)/864e5)}}
window.__age=function(a,b){return age(parts(a),parts(b))};
function today(){var n=new Date(),p=function(x){return('0'+x).slice(-2)};return n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate())}
$('on').value=today();
$('go').addEventListener('click',function(){
 var f=parts($('dob').value),t=parts($('on').value||today());
 if(!f){T.status($('msg'),'Enter a valid date of birth.','err');$('res').hidden=true;return}
 if(!t){T.status($('msg'),'Enter a valid comparison date.','err');$('res').hidden=true;return}
 if(f.y<1900){T.status($('msg'),'Please enter a date of birth from 1900 or later.','err');$('res').hidden=true;return}
 if(new Date(f.y,f.m-1,f.d)>new Date(t.y,t.m-1,t.d)){T.status($('msg'),'The date of birth cannot be after the comparison date.','err');$('res').hidden=true;return}
 var r=age(f,t);T.status($('msg'),'');
 $('y').textContent=r.y;$('m').textContent=r.m;$('d').textContent=r.d;$('tm').textContent=r.tm.toLocaleString();$('tw').textContent=r.tw.toLocaleString();$('td').textContent=r.td.toLocaleString();
 $('nb').textContent=r.next===0?'Today! 🎂':'in '+r.next+' day'+(r.next===1?'':'s');$('res').hidden=false});
$('clr').addEventListener('click',function(){$('dob').value='';$('on').value=today();$('res').hidden=true;T.status($('msg'),'')});
})();''',
 steps=['Enter your date of birth.','Leave the second date as today, or pick another date to calculate age on that day.','Press Calculate age.','Read your age in years, months and days, plus the extra totals.'],
 faqs=[('How are months and days counted?','Full years are counted first, then full months, and the remaining days. Month lengths are taken into account.'),
  ('What about leap-day birthdays?','For someone born on 29 February, the next birthday in a non-leap year is counted as 1 March.'),
  ('Is my date of birth stored?','No. The calculation happens in your browser and nothing is saved or sent.')],
 related=['timestamp-converter','percentage-calculator','loan-calculator']),

dict(slug='unit-converter', name='Unit Converter', cat='calculators',
 icon='<path d="M3 17 17 3l4 4L7 21zM8 12l2 2M11 9l2 2M14 6l2 2"/>',
 title='Unit Converter – Length, Weight, Temperature & More | ToolNest',
 desc='Convert between common units of length, weight, temperature, area and volume. Fast, accurate and free to use in your browser.',
 short='Length, weight, temperature, area, volume',
 kw='unit converter length weight mass temperature area volume metric imperial',
 intro='Convert values between metric and imperial units. Choose a category, enter a number and pick the units. Results update as you type.',
 libs=[],
 ui='''<div class="field"><label for="cat">Category</label><select id="cat"><option value="length">Length</option><option value="weight">Weight</option><option value="temperature">Temperature</option><option value="area">Area</option><option value="volume">Volume</option></select></div>
<div class="grid-2">
 <div class="field"><label for="val">Value</label><input type="text" id="val" inputmode="decimal" value="1" autocomplete="off"></div>
 <div class="field"><label for="from">From</label><select id="from"></select></div>
 <div class="field"><label for="to">To</label><select id="to"></select></div>
 <div class="field"><span class="lbl">&nbsp;</span><button class="btn secondary" id="swap" type="button">Swap units</button></div>
</div>
<p class="status" id="msg" role="status" hidden></p>
<div class="stat big"><span id="eq">Result</span><strong id="res">–</strong></div>
<div class="row"><button class="btn" id="cp" type="button" data-copy="res">Copy result</button></div>''',
 js=r'''(function(){var T=TN,$=T.$;
var U={
 length:{m:['Meters (m)',1],km:['Kilometers (km)',1000],cm:['Centimeters (cm)',.01],mm:['Millimeters (mm)',.001],mi:['Miles (mi)',1609.344],yd:['Yards (yd)',.9144],ft:['Feet (ft)',.3048],in:['Inches (in)',.0254],nmi:['Nautical miles',1852]},
 weight:{kg:['Kilograms (kg)',1],g:['Grams (g)',.001],mg:['Milligrams (mg)',1e-6],t:['Metric tons (t)',1000],lb:['Pounds (lb)',.45359237],oz:['Ounces (oz)',.028349523125],st:['Stone (st)',6.35029318]},
 area:{m2:['Square meters (m²)',1],km2:['Square kilometers (km²)',1e6],cm2:['Square centimeters (cm²)',1e-4],ha:['Hectares (ha)',1e4],ac:['Acres',4046.8564224],ft2:['Square feet (ft²)',.09290304],in2:['Square inches (in²)',6.4516e-4],yd2:['Square yards (yd²)',.83612736],mi2:['Square miles (mi²)',2589988.110336]},
 volume:{l:['Liters (L)',1],ml:['Milliliters (mL)',.001],m3:['Cubic meters (m³)',1000],gal:['US gallons',3.785411784],qt:['US quarts',.946352946],pt:['US pints',.473176473],cup:['US cups',.2365882365],floz:['US fluid ounces',.0295735295625],tbsp:['US tablespoons',.01478676478125],tsp:['US teaspoons',.00492892159375]},
 temperature:{c:['Celsius (°C)'],f:['Fahrenheit (°F)'],k:['Kelvin (K)']}};
function temp(v,a,b){var c=a==='c'?v:a==='f'?(v-32)*5/9:v-273.15;return b==='c'?c:b==='f'?c*9/5+32:c+273.15}
function convert(cat,v,a,b){if(cat==='temperature')return temp(v,a,b);return v*U[cat][a][1]/U[cat][b][1]}
window.__unit=convert;
function fmt(x){if(x===0)return'0';var ax=Math.abs(x);if(ax<1e-6||ax>=1e15)return x.toExponential(6);return Number(x.toPrecision(10)).toLocaleString('en-US',{maximumFractionDigits:10})}
function fill(){var cat=$('cat').value,f=$('from'),t=$('to');f.textContent='';t.textContent='';
 Object.keys(U[cat]).forEach(function(k,i){[f,t].forEach(function(s,j){var o=document.createElement('option');o.value=k;o.textContent=U[cat][k][0];s.appendChild(o)})});
 f.selectedIndex=0;t.selectedIndex=Math.min(1,t.options.length-1);if(cat==='length')t.value='ft';if(cat==='weight')t.value='lb';if(cat==='temperature')t.value='f';if(cat==='area')t.value='ft2';if(cat==='volume')t.value='gal';calc()}
function calc(){var raw=$('val').value.trim().replace(',','.');
 if(raw===''){T.status($('msg'),'');$('res').textContent='–';$('eq').textContent='Result';return}
 if(!/^-?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(raw)){T.status($('msg'),'Enter a valid number.','err');$('res').textContent='–';return}
 var v=Number(raw),cat=$('cat').value,a=$('from').value,b=$('to').value;
 if(cat!=='temperature'&&false){}
 if(cat==='temperature'&&a==='k'&&v<0||cat==='temperature'&&a==='c'&&v<-273.15||cat==='temperature'&&a==='f'&&v<-459.67){T.status($('msg'),'That temperature is below absolute zero.','err');$('res').textContent='–';return}
 T.status($('msg'),'');var r=convert(cat,v,a,b);$('res').textContent=fmt(r);$('eq').textContent=fmt(v)+' '+U[cat][a][0]+' ='}
$('cat').addEventListener('change',fill);['val','from','to'].forEach(function(id){$(id).addEventListener('input',calc);$(id).addEventListener('change',calc)});
$('swap').addEventListener('click',function(){var a=$('from').value;$('from').value=$('to').value;$('to').value=a;calc()});
fill();
})();''',
 steps=['Choose a category such as Length or Temperature.','Type the value you want to convert.','Select the From and To units. Use Swap units to reverse them.','Read the result and press Copy result if you need it.'],
 faqs=[('Which gallons and ounces are used?','Volume units such as gallons, cups and fluid ounces are US customary units. Ounces in the Weight category are avoirdupois ounces.'),
  ('How accurate are the results?','Results use exact conversion factors and are shown with up to 10 significant digits.'),
  ('Can I convert negative temperatures?','Yes, down to absolute zero (−273.15 °C, −459.67 °F, 0 K).')],
 related=['percentage-calculator','loan-calculator','age-calculator']),

dict(slug='percentage-calculator', name='Percentage Calculator', cat='calculators',
 icon='<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
 title='Percentage Calculator – % Of, Increase & Decrease | ToolNest',
 desc='Calculate X% of a number, what percent one number is of another, and percentage increase or decrease. Instant results.',
 short='% of a number, change and more',
 kw='percentage percent calculator increase decrease change discount of',
 intro='Four common percentage calculations in one place. Type your numbers and the answers appear straight away. Good for discounts, tips, grades, growth rates and price changes.',
 libs=[],
 ui='''<div class="grid-2">
 <div class="tool" style="margin:0"><h2 style="margin:0 0 .6rem;font-size:1.05rem">What is X% of Y?</h2>
  <div class="field"><label for="a1">Percentage (%)</label><input type="text" id="a1" inputmode="decimal"></div>
  <div class="field"><label for="b1">Number</label><input type="text" id="b1" inputmode="decimal"></div>
  <div class="stat big"><span>Result</span><strong id="r1">–</strong></div></div>
 <div class="tool" style="margin:0"><h2 style="margin:0 0 .6rem;font-size:1.05rem">X is what % of Y?</h2>
  <div class="field"><label for="a2">X</label><input type="text" id="a2" inputmode="decimal"></div>
  <div class="field"><label for="b2">Y</label><input type="text" id="b2" inputmode="decimal"></div>
  <div class="stat big"><span>Result</span><strong id="r2">–</strong></div></div>
 <div class="tool" style="margin:0"><h2 style="margin:0 0 .6rem;font-size:1.05rem">Percentage change</h2>
  <div class="field"><label for="a3">From (old value)</label><input type="text" id="a3" inputmode="decimal"></div>
  <div class="field"><label for="b3">To (new value)</label><input type="text" id="b3" inputmode="decimal"></div>
  <div class="stat big"><span id="l3">Increase / decrease</span><strong id="r3">–</strong></div></div>
 <div class="tool" style="margin:0"><h2 style="margin:0 0 .6rem;font-size:1.05rem">Increase or decrease a number by X%</h2>
  <div class="field"><label for="a4">Number</label><input type="text" id="a4" inputmode="decimal"></div>
  <div class="field"><label for="b4">Percentage (%)</label><input type="text" id="b4" inputmode="decimal"></div>
  <div class="grid-2"><div class="stat"><span>Increased</span><strong id="r4">–</strong></div><div class="stat"><span>Decreased</span><strong id="r5">–</strong></div></div></div>
</div>
<p class="status" id="msg" role="status" hidden></p>''',
 js=r'''(function(){var T=TN,$=T.$;
function num(id){var s=$(id).value.trim().replace(',','.');if(s==='')return null;if(!/^-?(\d+\.?\d*|\.\d+)$/.test(s))return NaN;return Number(s)}
function f(x){return Number(x.toPrecision(12)).toLocaleString('en-US',{maximumFractionDigits:8})}
var calc={
 of:function(p,n){return p/100*n},
 isOf:function(x,y){return x/y*100},
 change:function(a,b){return(b-a)/Math.abs(a)*100}};
window.__pct=calc;
function upd(){var bad=false,errs=[];
 var a=num('a1'),b=num('b1');$('r1').textContent=(a===null||b===null)?'–':(isNaN(a)||isNaN(b))?(bad=true,'–'):f(calc.of(a,b));
 a=num('a2');b=num('b2');if(a===null||b===null)$('r2').textContent='–';else if(isNaN(a)||isNaN(b)){bad=true;$('r2').textContent='–'}else if(b===0){errs.push('Y cannot be zero in "X is what % of Y".');$('r2').textContent='–'}else $('r2').textContent=f(calc.isOf(a,b))+'%';
 a=num('a3');b=num('b3');$('l3').textContent='Increase / decrease';
 if(a===null||b===null)$('r3').textContent='–';else if(isNaN(a)||isNaN(b)){bad=true;$('r3').textContent='–'}else if(a===0){errs.push('The old value cannot be zero when calculating percentage change.');$('r3').textContent='–'}
 else{var c=calc.change(a,b);$('r3').textContent=(c>0?'+':'')+f(c)+'%';$('l3').textContent=c>0?'Percentage increase':c<0?'Percentage decrease':'No change'}
 a=num('a4');b=num('b4');if(a===null||b===null){$('r4').textContent='–';$('r5').textContent='–'}else if(isNaN(a)||isNaN(b)){bad=true;$('r4').textContent='–';$('r5').textContent='–'}else{$('r4').textContent=f(a*(1+b/100));$('r5').textContent=f(a*(1-b/100))}
 if(bad)errs.unshift('Please enter numbers only.');T.status($('msg'),errs.join(' '),errs.length?'err':'')}
document.querySelectorAll('.tool input').forEach(function(i){i.addEventListener('input',upd)});
})();''',
 steps=['Find the calculation you need among the four boxes.','Enter your numbers. Decimals are allowed, for example 12.5.','Read the result straight away. There is no button to press.'],
 faqs=[('How do I calculate a discount?','Use the last box. Enter the price and the discount percentage, then read the Decreased value for the new price.'),
  ('How is percentage change calculated?','It is (new value − old value) ÷ old value × 100. A positive result is an increase and a negative result is a decrease.'),
  ('Why does it say the value cannot be zero?','A percentage of zero is defined: X% of 0 equals 0. However, finding what percent X is of 0, or calculating percentage change from an old value of 0, requires division by zero and is undefined.')],
 related=['unit-converter','loan-calculator','age-calculator']),

dict(slug='loan-calculator', name='Loan Calculator', cat='calculators',
 icon='<circle cx="12" cy="12" r="9"/><path d="M14.5 9a2.5 2 0 0 0-2.5-1.5c-1.5 0-2.5.8-2.5 2s1 1.7 2.5 2 2.5.8 2.5 2-1 2-2.5 2A2.5 2 0 0 1 9.5 15M12 6v2M12 16v2"/>',
 title='Loan Calculator – Monthly Payment & Total Interest | ToolNest',
 desc='Calculate your monthly loan payment, total interest and total repayment. Includes a full amortization schedule. Works with any currency.',
 short='Monthly payment, interest and total cost',
 kw='loan calculator monthly payment interest mortgage amortization repayment',
 intro='Estimate what a loan will cost. Enter the amount, the yearly interest rate and the duration to see the monthly payment, total interest and total repayment, with a month-by-month schedule.',
 libs=[],
 ui='''<div class="grid-3">
 <div class="field"><label for="amt">Loan amount</label><input type="text" id="amt" inputmode="decimal" placeholder="200000"></div>
 <div class="field"><label for="rate">Annual interest rate (%)</label><input type="text" id="rate" inputmode="decimal" placeholder="5.5"></div>
 <div class="field"><label for="term">Duration</label><div class="row" style="margin:0"><input type="text" id="term" inputmode="numeric" placeholder="20" style="flex:1"><select id="tu" aria-label="Duration unit" style="width:auto"><option value="y">years</option><option value="m">months</option></select></div></div>
</div>
<div class="row"><button class="btn" id="go" type="button">Calculate</button><button class="btn secondary" id="clr" type="button">Reset</button></div>
<p class="status" id="msg" role="status" hidden></p>
<div id="res" hidden>
 <div class="stats"><div class="stat big"><span>Monthly payment</span><strong id="pm">–</strong></div><div class="stat"><span>Total interest</span><strong id="ti">–</strong></div><div class="stat"><span>Total repayment</span><strong id="tr">–</strong></div></div>
 <details><summary>Amortization schedule</summary><div class="sched-wrap"><table class="sched"><thead><tr><th scope="col">Month</th><th scope="col">Payment</th><th scope="col">Principal</th><th scope="col">Interest</th><th scope="col">Balance</th></tr></thead><tbody id="sb"></tbody></table></div></details>
 <p class="lbl">Amounts have no currency symbol, so they work with any currency. Results are estimates and assume fixed monthly payments.</p>
</div>''',
 js=r'''(function(){var T=TN,$=T.$;
function pay(P,apr,n){var r=apr/100/12;return r===0?P/n:P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1)}
function sched(P,apr,n){var r=apr/100/12,m=pay(P,apr,n),b=P,rows=[],ti=0;
 for(var i=1;i<=n;i++){var int=b*r,pr=m-int;if(i===n)pr=b;b=Math.max(0,b-pr);ti+=int;rows.push([i,pr+int,pr,int,b])}
 return{m:m,ti:ti,tr:m*n,rows:rows}}
window.__loan=sched;
function f(x){return x.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}
function num(id){var s=$(id).value.trim().replace(/,/g,'.');return/^(\d+\.?\d*|\.\d+)$/.test(s)?Number(s):NaN}
$('go').addEventListener('click',function(){var P=num('amt'),apr=num('rate'),t=num('term'),n=Math.round($('tu').value==='y'?t*12:t),err='';
 if(!(P>0))err='Enter a loan amount greater than zero.';else if(P>1e12)err='The loan amount is too large.';
 else if(isNaN(apr)||apr<0||apr>100)err='Enter an interest rate between 0 and 100.';
 else if(!(n>=1))err='Enter a duration of at least one month.';else if(n>600)err='The duration cannot exceed 50 years (600 months).';
 if(err){T.status($('msg'),err,'err');$('res').hidden=true;return}
 T.status($('msg'),'');var s=sched(P,apr,n);$('pm').textContent=f(s.m);$('ti').textContent=f(s.ti);$('tr').textContent=f(s.tr);
 var tb=$('sb');tb.textContent='';s.rows.forEach(function(r){var tr=document.createElement('tr');r.forEach(function(v,i){var td=document.createElement('td');td.textContent=i===0?v:f(v);tr.appendChild(td)});tb.appendChild(tr)});
 $('res').hidden=false});
$('clr').addEventListener('click',function(){['amt','rate','term'].forEach(function(i){$(i).value=''});$('res').hidden=true;T.status($('msg'),'')});
['amt','rate','term'].forEach(function(i){$(i).addEventListener('keydown',function(e){if(e.key==='Enter')$('go').click()})});
})();''',
 steps=['Enter the loan amount and the annual interest rate.','Enter the duration and choose years or months.','Press Calculate.','Read the monthly payment, total interest and total repayment, and open the schedule for the month-by-month breakdown.'],
 faqs=[('Which formula is used?','The standard fixed-payment (annuity) formula: payment = P × r × (1+r)^n ÷ ((1+r)^n − 1), where r is the monthly rate and n the number of months.'),
  ('Does it include fees or insurance?','No. It covers principal and interest only. Fees, taxes and insurance would raise the real cost.'),
  ('Does it work for any currency?','Yes. Amounts are shown without a currency symbol, so use the currency of your loan.')],
 related=['percentage-calculator','unit-converter','age-calculator']),

dict(slug='color-picker', name='Color Picker & Converter', cat='calculators',
 icon='<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 1.5-2s0-2 1.5-2h2a3 3 0 0 0 3-3A9 9 0 0 0 12 3z"/><circle cx="8" cy="11" r="1"/><circle cx="12" cy="7.5" r="1"/><circle cx="16" cy="11" r="1"/>',
 title='Color Picker & Converter – HEX, RGB, HSL | ToolNest',
 desc='Pick a color and get its HEX, RGB and HSL values. Paste any color code to convert it. Copy values with one click.',
 short='Pick a color, get HEX, RGB and HSL',
 kw='color picker hex rgb hsl converter code web design',
 intro='Choose a color with the picker or paste a HEX, RGB or HSL code to convert it. All three formats appear together, ready to copy into your CSS or design tool.',
 libs=[],
 ui='''<div class="swatch" id="sw" role="img" aria-label="Selected color preview"></div>
<div class="grid-2">
 <div class="field"><label for="pick">Pick a color</label><input type="color" id="pick" value="#087653"></div>
 <div class="field"><label for="code">Or enter a color code</label><input type="text" id="code" placeholder="#087653, rgb(8,118,83) or hsl(161,87%,25%)" autocomplete="off" spellcheck="false"></div>
</div>
<p class="status" id="msg" role="status" hidden></p>
<div class="kv">
 <span class="lbl">HEX</span><code id="hex"></code><button class="btn secondary small" type="button" data-copy="hex">Copy</button>
 <span class="lbl">RGB</span><code id="rgb"></code><button class="btn secondary small" type="button" data-copy="rgb">Copy</button>
 <span class="lbl">HSL</span><code id="hsl"></code><button class="btn secondary small" type="button" data-copy="hsl">Copy</button>
</div>''',
 js=r'''(function(){var T=TN,$=T.$;
function rgb2hsl(r,g,b){r/=255;g/=255;b/=255;var mx=Math.max(r,g,b),mn=Math.min(r,g,b),h=0,s=0,l=(mx+mn)/2,d=mx-mn;
 if(d){s=l>.5?d/(2-mx-mn):d/(mx+mn);h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h*=60}
 return[Math.round(h)%360,Math.round(s*100),Math.round(l*100)]}
function hsl2rgb(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;var c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2,r,g,b;
 if(h<60){r=c;g=x;b=0}else if(h<120){r=x;g=c;b=0}else if(h<180){r=0;g=c;b=x}else if(h<240){r=0;g=x;b=c}else if(h<300){r=x;g=0;b=c}else{r=c;g=0;b=x}
 return[Math.round((r+m)*255),Math.round((g+m)*255),Math.round((b+m)*255)]}
function parse(s){s=s.trim();var m;
 if(m=/^#?([0-9a-f]{3})$/i.exec(s)){var h=m[1];return h.split('').map(function(c){return parseInt(c+c,16)})}
 if(m=/^#?([0-9a-f]{6})$/i.exec(s)){var h2=m[1];return[0,2,4].map(function(i){return parseInt(h2.substr(i,2),16)})}
 if(m=/^rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*(?:[,/]\s*[\d.]+%?\s*)?\)$/i.exec(s)){var v=[+m[1],+m[2],+m[3]];return v.some(function(x){return x>255})?null:v}
 if(m=/^hsla?\(\s*(-?\d+(?:\.\d+)?)(?:deg)?\s*[, ]\s*(\d{1,3}(?:\.\d+)?)%\s*[, ]\s*(\d{1,3}(?:\.\d+)?)%\s*(?:[,/]\s*[\d.]+%?\s*)?\)$/i.exec(s)){if(+m[2]>100||+m[3]>100)return null;return hsl2rgb(+m[1],+m[2],+m[3])}
 return null}
window.__color={parse:parse,rgb2hsl:rgb2hsl,hsl2rgb:hsl2rgb};
function show(rgb){var hex='#'+rgb.map(function(x){return('0'+x.toString(16)).slice(-2)}).join('').toUpperCase(),hsl=rgb2hsl(rgb[0],rgb[1],rgb[2]);
 $('hex').textContent=hex;$('rgb').textContent='rgb('+rgb.join(', ')+')';$('hsl').textContent='hsl('+hsl[0]+', '+hsl[1]+'%, '+hsl[2]+'%)';
 $('sw').style.background=hex;$('pick').value=hex.toLowerCase()}
$('pick').addEventListener('input',function(){$('code').value='';T.status($('msg'),'');show(parse(this.value))});
$('code').addEventListener('input',function(){var v=this.value;if(!v.trim()){T.status($('msg'),'');return}
 var rgb=parse(v);if(!rgb){T.status($('msg'),'Not a valid color. Try #087653, rgb(8, 118, 83) or hsl(161, 87%, 25%).','err');return}T.status($('msg'),'');show(rgb)});
show(parse('#087653'));
})();''',
 steps=['Click the color box to open your browser color picker and choose a color.','Or paste a HEX, RGB or HSL code into the text box to convert it.','Use the Copy button next to the format you need.'],
 faqs=[('Which color formats are supported?','You can enter HEX (#RGB or #RRGGBB), rgb() and hsl() values. Results are shown in all three.'),
  ('Why do HSL values look rounded?','HSL is shown as whole numbers, so converting back to RGB can differ by one unit.'),
  ('Does it support transparency?','Alpha values are accepted when you paste rgba() or hsla(), but the output covers opaque colors only.')],
 related=['unit-converter','percentage-calculator','image-format-converter']),
]
