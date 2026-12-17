/* ToolNest – UUID Generator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,cur=[];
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
})();
