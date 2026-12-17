/* ToolNest – QR Code Generator. Runs entirely in the browser. */
(function(){var T=TN,$=T.$;
if(qrcode.stringToBytesFuncs&&qrcode.stringToBytesFuncs['UTF-8'])qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];
function draw(){var v=$('txt').value;
 if(!v.trim()){$('res').hidden=true;$('empty').hidden=false;T.status($('msg'),'');return}
 $('empty').hidden=true;var qr;
 try{qr=qrcode(0,$('ec').value);qr.addData(v);qr.make()}
 catch(e){$('res').hidden=true;T.status($('msg'),'This text is too long for a QR code at this error-correction level. Shorten it or choose Low.','err');return}
 T.status($('msg'),'');var n=qr.getModuleCount(),size=+$('size').value,q=4,tot=n+q*2,cv=$('cv'),x;
 cv.width=size;cv.height=size;x=cv.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,size,size);x.fillStyle='#000';
 for(var r=0;r<n;r++)for(var c=0;c<n;c++)if(qr.isDark(r,c)){
  var x0=Math.floor((c+q)*size/tot),x1=Math.floor((c+q+1)*size/tot),y0=Math.floor((r+q)*size/tot),y1=Math.floor((r+q+1)*size/tot);
  x.fillRect(x0,y0,x1-x0,y1-y0)}
 $('res').hidden=false}
['input','change'].forEach(function(e){$('txt').addEventListener(e,draw);$('size').addEventListener(e,draw);$('ec').addEventListener(e,draw)});
$('dl').addEventListener('click',async function(){var b=await T.toBlob($('cv'),'image/png');if(b)T.download(b,'qr-code.png')});
})();
