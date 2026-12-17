/* ToolNest – JSON Formatter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
