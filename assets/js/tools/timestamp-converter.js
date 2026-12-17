/* ToolNest – Timestamp Converter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
var tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'local',off=-new Date().getTimezoneOffset();
function offStr(d){var o=-d.getTimezoneOffset(),s=o<0?'-':'+';o=Math.abs(o);return'UTC'+s+('0'+Math.floor(o/60)).slice(-2)+':'+('0'+o%60).slice(-2)}
$('tz').textContent=tz+' ('+offStr(new Date())+')';
function tick(){$('now').textContent=Math.floor(Date.now()/1000)}tick();setInterval(tick,1000);
function toDate(v,unit){v=v.trim();if(!/^-?\d+$/.test(v))throw new Error('Enter a whole number, for example 1700000000.');
 var n=Number(v),ms=unit==='ms'?n:unit==='s'?n*1000:(Math.abs(n)>=1e11?n:n*1000),d=new Date(ms);
 if(isNaN(d.getTime()))throw new Error('That timestamp is outside the supported date range.');return{d:d,ms:ms}}
window.__tsToDate=toDate;
function a(){var v=$('ts').value;if(!v.trim()){$('r1').hidden=true;T.status($('msg1'),'');return}
 try{var r=toDate(v,$('unit').value),d=r.d;
  $('o_utc').textContent=d.toUTCString();
  $('o_loc').textContent=d.toLocaleString(undefined,{dateStyle:'full',timeStyle:'long'})+' ('+offStr(d)+', '+tz+')';
  $('o_iso').textContent=d.toISOString();$('r1').hidden=false;
  T.status($('msg1'),$('unit').value==='auto'?'Detected as '+(Math.abs(Number(v))>=1e11?'milliseconds':'seconds')+'.':'')}
 catch(e){$('r1').hidden=true;T.status($('msg1'),e.message,'err')}}
function fromParts(s,utc){var m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?$/.exec(s);if(!m)return null;
 var p=m.slice(1).map(function(x){return x===undefined?0:+x});
 return utc?Date.UTC(p[0],p[1]-1,p[2],p[3],p[4],p[5]):new Date(p[0],p[1]-1,p[2],p[3],p[4],p[5]).getTime()}
window.__fromParts=fromParts;
function b(){var v=$('dt').value;if(!v){$('r2').hidden=true;T.status($('msg2'),'');return}
 var ms=fromParts(v,$('zone').value==='utc');
 if(ms===null||isNaN(ms)){$('r2').hidden=true;T.status($('msg2'),'Enter a valid date and time.','err');return}
 T.status($('msg2'),'');$('o_s').textContent=Math.floor(ms/1000);$('o_ms').textContent=ms;$('r2').hidden=false}
['input','change'].forEach(function(e){$('ts').addEventListener(e,a);$('unit').addEventListener(e,a);$('dt').addEventListener(e,b);$('zone').addEventListener(e,b)});
$('usenow').addEventListener('click',function(){var n=new Date(),p=function(x){return('0'+x).slice(-2)};
 $('ts').value=Math.floor(n.getTime()/1000);$('unit').value='s';
 $('dt').value=n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate())+'T'+p(n.getHours())+':'+p(n.getMinutes())+':'+p(n.getSeconds());$('zone').value='local';a();b()});
})();
