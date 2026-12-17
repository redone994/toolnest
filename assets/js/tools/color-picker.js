/* ToolNest – Color Picker & Converter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
function rgb2hsl(r,g,b){r/=255;g/=255;b/=255;var mx=Math.max(r,g,b),mn=Math.min(r,g,b),h=0,s=0,l=(mx+mn)/2,d=mx-mn;
 if(d){s=l>.5?d/(2-mx-mn):d/(mx+mn);h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h*=60}
 return[Math.round(h)%360,Math.round(s*100),Math.round(l*100)]}
function hsl2rgb(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;var c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2,r,g,b;
 if(h<60){r=c;g=x;b=0}else if(h<120){r=x;g=c;b=0}else if(h<180){r=0;g=c;b=x}else if(h<240){r=0;g=x;b=c}else if(h<300){r=x;g=0;b=c}else{r=c;g=0;b=x}
 return[Math.round((r+m)*255),Math.round((g+m)*255),Math.round((b+m)*255)]}
function parse(s){s=s.trim();var m;
 if(m=/^#?([0-9a-f]{3})$/i.exec(s)){var h=m[1];return h.split('').map(function(c){return parseInt(c+c,16)})}
 if(m=/^#?([0-9a-f]{6})$/i.exec(s)){var h2=m[1];return[0,2,4].map(function(i){return parseInt(h2.substr(i,2),16)})}
 if(m=/^rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*(?:[,/]\s*[\d.]+%?\s*)?\)$/i.exec(s)){var v=[+m[1],+m[2],+m[3]];return v.some(function(x){return x>255})?null:v}
 if(m=/^hsla?\(\s*(-?\d+(?:\.\d+)?)(?:deg)?\s*[, ]\s*(\d{1,3}(?:\.\d+)?)%\s*[, ]\s*(\d{1,3}(?:\.\d+)?)%\s*(?:[,/]\s*[\d.]+%?\s*)?\)$/i.exec(s)){if(+m[2]>100||+m[3]>100)return null;return hsl2rgb(+m[1],+m[2],+m[3])}
 return null}
window.__color={parse:parse,rgb2hsl:rgb2hsl,hsl2rgb:hsl2rgb};
function show(rgb){var hex='#'+rgb.map(function(x){return('0'+x.toString(16)).slice(-2)}).join('').toUpperCase(),hsl=rgb2hsl(rgb[0],rgb[1],rgb[2]);
 $('hex').textContent=hex;$('rgb').textContent='rgb('+rgb.join(', ')+')';$('hsl').textContent='hsl('+hsl[0]+', '+hsl[1]+'%, '+hsl[2]+'%)';
 $('sw').style.background=hex;$('pick').value=hex.toLowerCase()}
$('pick').addEventListener('input',function(){$('code').value='';T.status($('msg'),'');show(parse(this.value))});
$('code').addEventListener('input',function(){var v=this.value;if(!v.trim()){T.status($('msg'),'');return}
 var rgb=parse(v);if(!rgb){T.status($('msg'),'Not a valid color. Try #087653, rgb(8, 118, 83) or hsl(161, 87%, 25%).','err');return}T.status($('msg'),'');show(rgb)});
show(parse('#087653'));
})();
