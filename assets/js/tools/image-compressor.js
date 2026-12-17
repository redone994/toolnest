/* ToolNest – Image Compressor. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,file,img,url,out,pu,busy=0,OK=['image/jpeg','image/png','image/webp'];
T.drop($('drop'),$('file'),async function(f){var fl=f[0];
 if(OK.indexOf(fl.type)<0){T.status($('msg'),'Unsupported file. Please choose a JPG, PNG or WebP image.','err');return}
 if(fl.size>50*1048576){T.status($('msg'),'This file is larger than 50 MB. Please choose a smaller image.','err');return}
 T.status($('msg'),'Loading image…');
 try{var r=await T.loadImage(fl);if(url)URL.revokeObjectURL(url);img=r.img;url=r.url;file=fl;$('panel').hidden=false;$('so').textContent=T.fmtBytes(fl.size);await run()}
 catch(e){T.status($('msg'),e.message,'err')}});
async function run(){
 var id=++busy,want=$('fmt').value==='keep'?file.type:$('fmt').value;
 try{var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');
  if(want==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height)}
  x.drawImage(img,0,0);var b=await T.toBlob(c,want,$('q').value/100);
  if(id!==busy)return;
  if(!b||b.type!==want){T.status($('msg'),'Your browser cannot create this format. Try JPEG instead.','err');return}
  out=b;if(pu)URL.revokeObjectURL(pu);pu=URL.createObjectURL(b);$('prev').src=pu;
  $('sc').textContent=T.fmtBytes(b.size);var p=(1-b.size/file.size)*100;
  $('ss').textContent=p>=0?p.toFixed(1)+'%':'+'+Math.abs(p).toFixed(1)+'% larger';
  if(want==='image/png')T.status($('msg'),'PNG is lossless, so the quality slider has no effect. Choose WebP or JPEG for a smaller file.','warn');
  else if(b.size>=file.size)T.status($('msg'),'The result is not smaller than the original. Lower the quality or choose WebP.','warn');
  else T.status($('msg'),'Done. Your image was compressed in the browser.','ok');
 }catch(e){T.status($('msg'),'Could not compress this image. It may be too large for your browser.','err')}}
$('q').addEventListener('input',function(){$('qv').textContent=this.value;if(img)run()});
$('fmt').addEventListener('change',function(){if(img)run()});
$('dl').addEventListener('click',function(){if(out)T.download(out,T.baseName(file.name)+'-compressed.'+T.ext(out.type))});
})();
