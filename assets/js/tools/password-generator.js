/* ToolNest – Password Generator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
