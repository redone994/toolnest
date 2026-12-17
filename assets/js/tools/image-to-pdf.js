/* ToolNest – Image to PDF. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,items=[],out,OK=['image/jpeg','image/png','image/webp'],render;
render=T.fileList($('list'),items,function(){$('go').disabled=!items.length;$('res').hidden=true;if(!items.length)$('panel').hidden=true});
T.drop($('drop'),$('file'),function(f){var bad=0;
 f.forEach(function(fl){if(OK.indexOf(fl.type)<0||fl.size>50*1048576)bad++;else items.push({file:fl})});
 if(items.length>100){items.length=100}
 render();$('panel').hidden=!items.length;$('go').disabled=!items.length;$('res').hidden=true;
 T.status($('msg'),bad?bad+' file(s) skipped. Only JPG, PNG and WebP images up to 50 MB are accepted.':'',bad?'warn':'')});
async function prep(fl){
 if(fl.type==='image/png')return{png:true,bytes:await fl.arrayBuffer()};
 var r=await T.loadImage(fl),c=document.createElement('canvas');c.width=r.img.naturalWidth;c.height=r.img.naturalHeight;
 var x=c.getContext('2d'),jpg=fl.type==='image/jpeg';if(jpg){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height)}
 x.drawImage(r.img,0,0);URL.revokeObjectURL(r.url);
 var b=await T.toBlob(c,jpg?'image/jpeg':'image/png',.92);return{png:!jpg,bytes:await b.arrayBuffer()}}
$('go').addEventListener('click',async function(){
 if(!items.length)return;var btn=this;btn.disabled=true;$('res').hidden=true;
 try{var doc=await PDFLib.PDFDocument.create(),mode=$('size').value;
  for(var i=0;i<items.length;i++){T.status($('msg'),'Processing image '+(i+1)+' of '+items.length+'…');
   var p=await prep(items[i].file),im=p.png?await doc.embedPng(p.bytes):await doc.embedJpg(p.bytes),w=im.width,h=im.height;
   if(mode==='fit'){var pg=doc.addPage([w,h]);pg.drawImage(im,{x:0,y:0,width:w,height:h})}
   else{var pw=mode==='a4'?595.28:612,ph=mode==='a4'?841.89:792;if(w>h){var t=pw;pw=ph;ph=t}
    var m=28,s=Math.min((pw-2*m)/w,(ph-2*m)/h),dw=w*s,dh=h*s,pg2=doc.addPage([pw,ph]);
    pg2.drawImage(im,{x:(pw-dw)/2,y:(ph-dh)/2,width:dw,height:dh})}}
  var bytes=await doc.save();out=new Blob([bytes],{type:'application/pdf'});
  $('info').textContent=items.length+' page(s) · '+T.fmtBytes(out.size);$('res').hidden=false;T.status($('msg'),'Your PDF is ready.','ok')
 }catch(e){T.status($('msg'),'Could not create the PDF. One of the images may be damaged.','err')}
 btn.disabled=false});
$('dl').addEventListener('click',function(){if(out)T.download(out,'images.pdf')});
})();
