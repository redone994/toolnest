/* ToolNest – Case Converter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
