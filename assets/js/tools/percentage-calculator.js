/* ToolNest – Percentage Calculator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
