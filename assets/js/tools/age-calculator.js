/* ToolNest – Age Calculator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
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
})();
