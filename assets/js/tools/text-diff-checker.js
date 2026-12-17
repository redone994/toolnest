/* ToolNest – Text Diff Checker. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
function diff(a,b){var s=0;while(s<a.length&&s<b.length&&a[s]===b[s])s++;
 var ea=a.length,eb=b.length;while(ea>s&&eb>s&&a[ea-1]===b[eb-1]){ea--;eb--}
 var A=a.slice(s,ea),B=b.slice(s,eb),n=A.length,m=B.length;if(n*m>16000000)return null;
 var w=m+1,L=new Uint32Array((n+1)*w),i,j;
 for(i=n-1;i>=0;i--)for(j=m-1;j>=0;j--)L[i*w+j]=A[i]===B[j]?L[(i+1)*w+j+1]+1:Math.max(L[(i+1)*w+j],L[i*w+j+1]);
 var out=[];for(i=0;i<s;i++)out.push({t:'=',v:a[i]});
 i=0;j=0;while(i<n&&j<m){if(A[i]===B[j]){out.push({t:'=',v:A[i]});i++;j++}else if(L[(i+1)*w+j]>=L[i*w+j+1])out.push({t:'-',v:A[i++]});else out.push({t:'+',v:B[j++]})}
 while(i<n)out.push({t:'-',v:A[i++]});while(j<m)out.push({t:'+',v:B[j++]});
 for(var k=ea;k<a.length;k++)out.push({t:'=',v:a[k]});return out}
window.__diff=diff;
$('go').addEventListener('click',function(){
 var A=$('a').value,B=$('b').value,mode=$('mode').value;
 if(!A&&!B){T.status($('msg'),'Enter text in at least one of the boxes.','err');$('res').hidden=true;return}
 var ta,tb;if(mode==='line'){ta=A.split('\n');tb=B.split('\n')}else{ta=A.split(/(\s+)/).filter(Boolean);tb=B.split(/(\s+)/).filter(Boolean)}
 var ops=diff(ta,tb);
 if(!ops){T.status($('msg'),'These texts are too large to compare. Try comparing by line or use shorter texts.','err');$('res').hidden=true;return}
 var box=$('diff'),plain=[],add=0,rem=0;box.textContent='';
 ops.forEach(function(o){var el;
  if(mode==='line'){el=document.createElement('span');el.className='ln'+(o.t==='+'?' add':o.t==='-'?' del':'');el.textContent=(o.t==='='?'  ':o.t+' ')+o.v;plain.push((o.t==='='?'  ':o.t+' ')+o.v)}
  else{if(o.t==='='){el=document.createTextNode(o.v);plain.push(o.v)}else{el=document.createElement(o.t==='+'?'ins':'del');el.textContent=o.v;if(/\S/.test(o.v))plain.push(o.t==='+'?'{+'+o.v+'+}':'[-'+o.v+'-]');else plain.push(o.v)}}
  if(o.t==='+'&&(mode==='line'||/\S/.test(o.v)))add++;if(o.t==='-'&&(mode==='line'||/\S/.test(o.v)))rem++;
  box.appendChild(el)});
 $('plain').value=plain.join(mode==='line'?'\n':'');$('na').textContent=add;$('nr').textContent=rem;$('res').hidden=false;
 T.status($('msg'),add+rem===0?'The two texts are identical.':'','ok')});
$('clr').addEventListener('click',function(){$('a').value='';$('b').value='';$('res').hidden=true;T.status($('msg'),'');$('a').focus()});
})();
