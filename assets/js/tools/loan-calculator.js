/* ToolNest – Loan Calculator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
