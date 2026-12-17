/* ToolNest – Image Format Converter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,file,img,url,out,pu,busy=0,OK=['image/jpeg','image/png','image/webp'];
T.drop($('drop'),$('file'),async function(f){var fl=f[0];
 if(OK.indexOf(fl.type)<0){T.status($('msg'),'Unsupported file. Please choose a PNG, JPEG or WebP image.','err');return}
 if(fl.size>50*1048576){T.status($('msg'),'This file is larger than 50 MB.','err');return}
 try{var r=await T.loadImage(fl);if(url)URL.revokeObjectURL(url);img=r.img;url=r.url;file=fl;
  $('so').textContent=fl.type.replace('image/','').toUpperCase()+' · '+T.fmtBytes(fl.size);$('panel').hidden=false;await run()}
 catch(e){T.status($('msg'),e.message,'err')}});
async function run(){var id=++busy,want=$('fmt').value;
 try{var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');
  if(want==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height)}
  x.drawImage(img,0,0);var b=await T.toBlob(c,want,$('q').value/100);if(id!==busy)return;
  if(!b||b.type!==want){T.status($('msg'),'Your browser cannot create '+want.replace('image/','').toUpperCase()+' files. Choose PNG or JPEG.','err');return}
  out=b;if(pu)URL.revokeObjectURL(pu);pu=URL.createObjectURL(b);$('prev').src=pu;
  $('sc').textContent=want.replace('image/','').toUpperCase()+' · '+T.fmtBytes(b.size);
  T.status($('msg'),want==='image/jpeg'&&file.type!=='image/jpeg'?'Converted. JPEG has no transparency, so transparent areas are filled with white.':'Converted.','ok')
 }catch(e){T.status($('msg'),'Could not convert this image.','err')}}
$('fmt').addEventListener('change',function(){if(img)run()});
$('q').addEventListener('input',function(){$('qv').textContent=this.value;if(img)run()});
$('dl').addEventListener('click',function(){if(out)T.download(out,T.baseName(file.name)+'.'+T.ext(out.type))});
})();
