/* ToolNest – Image Resizer. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,file,img,url,out,pu,ratio=1,OK=['image/jpeg','image/png','image/webp'];
T.drop($('drop'),$('file'),async function(f){var fl=f[0];
 if(OK.indexOf(fl.type)<0){T.status($('msg'),'Unsupported file. Please choose a JPG, PNG or WebP image.','err');return}
 if(fl.size>50*1048576){T.status($('msg'),'This file is larger than 50 MB.','err');return}
 try{var r=await T.loadImage(fl);if(url)URL.revokeObjectURL(url);img=r.img;url=r.url;file=fl;
  ratio=img.naturalWidth/img.naturalHeight;$('w').value=img.naturalWidth;$('h').value=img.naturalHeight;
  $('orig').textContent=img.naturalWidth+' × '+img.naturalHeight+' px, '+T.fmtBytes(fl.size);$('panel').hidden=false;$('res').hidden=true;T.status($('msg'),'')}
 catch(e){T.status($('msg'),e.message,'err')}});
$('w').addEventListener('input',function(){if($('lock').checked&&this.value>0)$('h').value=Math.max(1,Math.round(this.value/ratio))});
$('h').addEventListener('input',function(){if($('lock').checked&&this.value>0)$('w').value=Math.max(1,Math.round(this.value*ratio))});
$('q').addEventListener('input',function(){$('qv').textContent=this.value});
$('go').addEventListener('click',async function(){
 var w=Math.round(+$('w').value),h=Math.round(+$('h').value);
 if(!(w>=1&&h>=1)){T.status($('msg'),'Enter a width and height of at least 1 pixel.','err');return}
 if(w>10000||h>10000||w*h>100000000){T.status($('msg'),'That size is too large. Use at most 10,000 px per side.','err');return}
 var want=$('fmt').value==='keep'?file.type:$('fmt').value;
 try{var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');
  if(want==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,w,h)}
  x.imageSmoothingQuality='high';x.drawImage(img,0,0,w,h);
  var b=await T.toBlob(c,want,$('q').value/100);
  if(!b||b.type!==want){T.status($('msg'),'Your browser cannot create this format. Try PNG or JPEG.','err');return}
  out=b;if(pu)URL.revokeObjectURL(pu);pu=URL.createObjectURL(b);$('prev').src=pu;
  $('nd').textContent=w+' × '+h+' px';$('ns').textContent=T.fmtBytes(b.size);$('res').hidden=false;T.status($('msg'),'Image resized.','ok')
 }catch(e){T.status($('msg'),'Could not resize this image.','err')}});
$('dl').addEventListener('click',function(){if(out)T.download(out,T.baseName(file.name)+'-'+$('w').value+'x'+$('h').value+'.'+T.ext(out.type))});
})();
