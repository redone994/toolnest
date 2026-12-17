/* ToolNest – Unit Converter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
