/* ToolNest – QR Code Reader. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,url,OK=['image/jpeg','image/png','image/webp'];
function scan(img){var best=null,sizes=[2000,1000,600];
 for(var i=0;i<sizes.length&&!best;i++){var s=Math.min(1,sizes[i]/Math.max(img.naturalWidth,img.naturalHeight)),
  w=Math.max(1,Math.round(img.naturalWidth*s)),h=Math.max(1,Math.round(img.naturalHeight*s)),c=document.createElement('canvas');
  c.width=w;c.height=h;var x=c.getContext('2d',{willReadFrequently:true});x.fillStyle='#fff';x.fillRect(0,0,w,h);x.drawImage(img,0,0,w,h);
  best=jsQR(x.getImageData(0,0,w,h).data,w,h,{inversionAttempts:'attemptBoth'})}
 return best}
T.drop($('drop'),$('file'),async function(f){var fl=f[0];
 if(OK.indexOf(fl.type)<0){T.status($('msg'),'Unsupported file. Please choose a JPG, PNG or WebP image.','err');return}
 try{var r=await T.loadImage(fl);if(url)URL.revokeObjectURL(url);url=r.url;$('prev').src=url;$('panel').hidden=false;
  var res=scan(r.img);
  if(res&&res.data){$('out').value=res.data;$('cp').disabled=false;T.status($('msg'),'QR code found.','ok')}
  else{$('out').value='';$('cp').disabled=true;T.status($('msg'),'No QR code was found. Try a sharper, closer image where the whole code is visible.','err')}
 }catch(e){T.status($('msg'),e.message,'err')}});
})();
