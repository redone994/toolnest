/* ToolNest – Word Counter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
function count(t){var words=(t.match(/\S+/g)||[]).length,
 sent=t.split(/[.!?…]+(?:\s|$)/).filter(function(x){return x.trim()}).length,
 para=t.split(/\n\s*\n/).filter(function(x){return x.trim()}).length;
 return{w:words,c:Array.from(t).length,cn:Array.from(t.replace(/\s/g,'')).length,s:sent,p:para}}
window.__count=count;
function upd(){var r=count($('txt').value);$('w').textContent=r.w;$('c').textContent=r.c;$('cn').textContent=r.cn;$('s').textContent=r.s;$('p').textContent=r.p;
 var sec=Math.round(r.w/238*60);$('r').textContent=sec<60?sec+' sec':Math.round(sec/60)+' min'}
$('txt').addEventListener('input',upd);
$('clr').addEventListener('click',function(){$('txt').value='';upd();$('txt').focus()});upd();
})();
