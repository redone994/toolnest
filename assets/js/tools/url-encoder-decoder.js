/* ToolNest – URL Encoder / Decoder. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
function go(d){var v=$('in').value;if(!v){T.status($('msg'),'Enter some text first.','err');return}
 try{var full=$('mode').value==='full';$('out').value=d?(full?decodeURI(v):decodeURIComponent(v)):(full?encodeURI(v):encodeURIComponent(v));T.status($('msg'),'')}
 catch(e){$('out').value='';T.status($('msg'),d?'Could not decode: the text contains an invalid percent sequence such as a stray %.':'Could not encode: the text contains an unpaired surrogate character.','err')}}
$('enc').addEventListener('click',function(){go(false)});$('dec').addEventListener('click',function(){go(true)});
$('clr').addEventListener('click',function(){$('in').value='';$('out').value='';T.status($('msg'),'');$('in').focus()});
})();
