/* ToolNest – Base64 Encoder / Decoder. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
function enc(s,safe){var b=new TextEncoder().encode(s),bin='';for(var i=0;i<b.length;i++)bin+=String.fromCharCode(b[i]);var r=btoa(bin);
 return safe?r.replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''):r}
function dec(s){s=s.replace(/\s+/g,'').replace(/-/g,'+').replace(/_/g,'/');
 if(!/^[A-Za-z0-9+/]*={0,2}$/.test(s)||s.length%4===1)throw new Error('This is not valid Base64. Use only letters, numbers, + and /.');
 while(s.length%4)s+='=';var bin=atob(s),b=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i);
 try{return new TextDecoder('utf-8',{fatal:true}).decode(b)}catch(e){throw new Error('The decoded data is not valid UTF-8 text. It may be binary data such as an image.')}}
window.__b64={enc:enc,dec:dec};
$('enc').addEventListener('click',function(){var v=$('in').value;if(!v){T.status($('msg'),'Enter some text to encode.','err');return}
 T.status($('msg'),'');$('out').value=enc(v,$('safe').checked)});
$('dec').addEventListener('click',function(){var v=$('in').value;if(!v.trim()){T.status($('msg'),'Enter some Base64 to decode.','err');return}
 try{$('out').value=dec(v);T.status($('msg'),'')}catch(e){$('out').value='';T.status($('msg'),e.message,'err')}});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();
