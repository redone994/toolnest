# Image + PDF tools (slugs 1-7)
DROP_IMG = '''<label class="drop" id="drop" for="file"><strong>Choose an image</strong><span>or drag and drop it here · JPG, PNG or WebP</span></label>
<input class="sr" type="file" id="file" accept="image/jpeg,image/png,image/webp">'''
DONE = '''<p class="status" id="msg" role="status" hidden></p>'''

TOOLS_A = [
dict(slug='image-compressor', name='Image Compressor', cat='image-tools',
 icon='<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M4 9h5V4M20 9h-5V4M4 15h5v5M20 15h-5v5"/>',
 title='Image Compressor – Compress JPG, PNG & WebP Online | ToolNest',
 desc='Compress JPG, PNG and WebP images in your browser. Adjust quality, see the size saved and download the smaller file. Nothing is uploaded.',
 short='Shrink JPG, PNG and WebP files',
 kw='compress reduce size jpg jpeg png webp optimize photo',
 intro='Make photos and graphics smaller so they load faster and fit email or upload limits. Pick a quality level, compare the file sizes and download the result. Your image never leaves your device.',
 libs=[],
 ui=DROP_IMG + '''
<div id="panel" hidden>
 <div class="grid-2">
  <div class="field"><label for="fmt">Output format</label>
   <select id="fmt"><option value="keep">Same as original</option><option value="image/jpeg">JPEG</option><option value="image/webp">WebP (smallest)</option></select></div>
  <div class="field"><label for="q">Quality: <output id="qv">75</output>%</label><input type="range" id="q" min="10" max="100" value="75"></div>
 </div>
 <div class="stats">
  <div class="stat"><span>Original size</span><strong id="so">–</strong></div>
  <div class="stat"><span>Compressed size</span><strong id="sc">–</strong></div>
  <div class="stat big"><span>Saved</span><strong id="ss">–</strong></div>
 </div>
 <div class="preview"><img id="prev" alt="Preview of the compressed image"></div>
 <div class="row"><button class="btn" id="dl" type="button">Download compressed image</button></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,file,img,url,out,pu,busy=0,OK=['image/jpeg','image/png','image/webp'];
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
})();''',
 steps=['Choose a JPG, PNG or WebP image, or drag it onto the box.','Move the quality slider. Around 70–80% usually looks the same but is much smaller.','Check the original size, the new size and the percentage saved.','Press Download compressed image.'],
 faqs=[('Is my image uploaded anywhere?','No. The image is compressed by your own browser using a canvas. It is never sent to a server.'),
  ('Which quality should I choose?','For photos, 70–80% is a good balance. Use a higher value for images with fine text or sharp edges.'),
  ('Why does a PNG not get smaller?','PNG is a lossless format and ignores the quality setting. Switch the output format to WebP or JPEG to reduce its size. JPEG does not support transparency, so transparent areas become white.')],
 related=['image-resizer','image-format-converter','image-to-pdf']),

dict(slug='image-resizer', name='Image Resizer', cat='image-tools',
 icon='<path d="M4 14v6h6M20 10V4h-6M4 20 20 4"/>',
 title='Image Resizer – Change Image Width & Height Online | ToolNest',
 desc='Resize JPG, PNG and WebP images to exact pixel dimensions. Keep the aspect ratio, preview the result and download it. Works in your browser.',
 short='Set an exact width and height',
 kw='resize scale dimensions pixels width height photo',
 intro='Set a new width and height in pixels for any JPG, PNG or WebP image. Lock the aspect ratio to avoid stretching. The resized image is created on your device and is never uploaded.',
 libs=[],
 ui=DROP_IMG + '''
<div id="panel" hidden>
 <p class="lbl">Original size: <span id="orig">–</span></p>
 <div class="grid-2">
  <div class="field"><label for="w">Width (px)</label><input type="number" id="w" min="1" max="10000" step="1" inputmode="numeric"></div>
  <div class="field"><label for="h">Height (px)</label><input type="number" id="h" min="1" max="10000" step="1" inputmode="numeric"></div>
 </div>
 <label class="check"><input type="checkbox" id="lock" checked> Keep aspect ratio</label>
 <div class="grid-2">
  <div class="field"><label for="fmt">Output format</label><select id="fmt"><option value="keep">Same as original</option><option value="image/png">PNG</option><option value="image/jpeg">JPEG</option><option value="image/webp">WebP</option></select></div>
  <div class="field"><label for="q">Quality (JPEG/WebP): <output id="qv">90</output>%</label><input type="range" id="q" min="40" max="100" value="90"></div>
 </div>
 <div class="row"><button class="btn" id="go" type="button">Resize image</button></div>
 <div id="res" hidden>
  <div class="stats"><div class="stat"><span>New size</span><strong id="nd">–</strong></div><div class="stat"><span>File size</span><strong id="ns">–</strong></div></div>
  <div class="preview"><img id="prev" alt="Preview of the resized image"></div>
  <div class="row"><button class="btn" id="dl" type="button">Download resized image</button></div>
 </div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,file,img,url,out,pu,ratio=1,OK=['image/jpeg','image/png','image/webp'];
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
})();''',
 steps=['Choose an image from your device.','Type a new width or height. With Keep aspect ratio on, the other value updates for you.','Pick an output format and press Resize image.','Check the preview, then press Download resized image.'],
 faqs=[('Will resizing reduce the quality?','Making an image smaller keeps it sharp. Making it much larger than the original will look soft because no new detail can be created.'),
  ('What is the maximum size?','You can use up to 10,000 pixels per side. Very large images may be limited by your device memory.'),
  ('Can I resize without keeping the ratio?','Yes. Untick Keep aspect ratio and enter any width and height. The image will be stretched to fit.')],
 related=['image-compressor','image-format-converter','image-to-pdf']),

dict(slug='image-format-converter', name='Image Format Converter', cat='image-tools',
 icon='<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
 title='Image Format Converter – PNG, JPG & WebP Online | ToolNest',
 desc='Convert images between PNG, JPEG and WebP in your browser. Choose the quality, preview the result and download it. No upload, no sign-up.',
 short='Convert between PNG, JPEG and WebP',
 kw='convert png jpg jpeg webp format change extension',
 intro='Change an image from PNG, JPEG or WebP to any of the other two. Choose the quality where the format supports it and download the converted file. Conversion happens locally in your browser.',
 libs=[],
 ui=DROP_IMG + '''
<div id="panel" hidden>
 <div class="grid-2">
  <div class="field"><label for="fmt">Convert to</label><select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg" selected>JPEG</option><option value="image/webp">WebP</option></select></div>
  <div class="field"><label for="q">Quality (JPEG/WebP): <output id="qv">90</output>%</label><input type="range" id="q" min="40" max="100" value="90"></div>
 </div>
 <div class="stats"><div class="stat"><span>Original</span><strong id="so">–</strong></div><div class="stat"><span>Converted</span><strong id="sc">–</strong></div></div>
 <div class="preview"><img id="prev" alt="Preview of the converted image"></div>
 <div class="row"><button class="btn" id="dl" type="button">Download converted image</button></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,file,img,url,out,pu,busy=0,OK=['image/jpeg','image/png','image/webp'];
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
})();''',
 steps=['Choose a PNG, JPEG or WebP image.','Select the format you want in Convert to.','For JPEG and WebP, adjust the quality slider if needed.','Check the preview and press Download converted image.'],
 faqs=[('Which formats are supported?','You can convert between PNG, JPEG and WebP. Some older browsers cannot create WebP files and will tell you so.'),
  ('What happens to transparency?','PNG and WebP keep transparency. JPEG cannot store it, so transparent areas are filled with white.'),
  ('Is the image sent to a server?','No. The conversion runs in your browser and the file stays on your device.')],
 related=['image-compressor','image-resizer','image-to-pdf']),

dict(slug='image-to-pdf', name='Image to PDF', cat='image-tools',
 icon='<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><circle cx="10" cy="13" r="1.2"/><path d="m8 19 3-3 2 2 2-2"/>',
 title='Image to PDF Converter – Combine Images Online | ToolNest',
 desc='Combine JPG, PNG and WebP images into one PDF file. Reorder pages, choose the page size and download. Files stay in your browser.',
 short='Combine images into one PDF',
 kw='image to pdf jpg png convert combine photos pdf document',
 intro='Turn one or many images into a single PDF. Put them in the order you want, pick a page size and download the document. Everything is built on your device, so private photos stay private.',
 libs=['pdf-lib.min.js'],
 ui='''<label class="drop" id="drop" for="file"><strong>Choose images</strong><span>or drag and drop them here · JPG, PNG or WebP · you can select several</span></label>
<input class="sr" type="file" id="file" accept="image/jpeg,image/png,image/webp" multiple>
<div id="panel" hidden>
 <ul class="list" id="list" aria-label="Images in the PDF"></ul>
 <div class="grid-2">
  <div class="field"><label for="size">Page size</label><select id="size"><option value="fit">Fit to each image</option><option value="a4">A4 with margins</option><option value="letter">US Letter with margins</option></select></div>
 </div>
 <div class="row"><button class="btn" id="go" type="button">Create PDF</button></div>
 <div id="res" hidden><div class="row"><button class="btn" id="dl" type="button">Download PDF</button><span id="info" class="lbl"></span></div></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,items=[],out,OK=['image/jpeg','image/png','image/webp'],render;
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
})();''',
 steps=['Choose one or more images, or drag them onto the box.','Use the arrows to change the order. Each image becomes one page.','Pick a page size: fit to the image, A4 or US Letter.','Press Create PDF, then Download PDF.'],
 faqs=[('How many images can I add?','Up to 100 images at once. The limit in practice depends on your device memory.'),
  ('Are my photos uploaded?','No. The PDF is created in your browser with the open-source pdf-lib library.'),
  ('Why is the PDF larger than my images?','JPEG photos are re-saved at high quality so they appear in the correct orientation. Compress the images first if you need a smaller PDF.')],
 related=['pdf-merger','pdf-splitter','image-compressor']),

dict(slug='pdf-merger', name='PDF Merger', cat='pdf-tools',
 icon='<path d="M8 3h7l4 4v10H8z"/><path d="M5 7v14h11"/>',
 title='PDF Merger – Combine PDF Files Online for Free | ToolNest',
 desc='Merge several PDF files into one document. Reorder the files and download the merged PDF. Processed locally, so your documents stay private.',
 short='Merge PDF files into one',
 kw='merge combine join pdf files documents',
 intro='Join two or more PDF files into a single document. Arrange them in the order you need and download the result. Your PDFs are processed in your browser and are never uploaded.',
 libs=['pdf-lib.min.js'],
 ui='''<label class="drop" id="drop" for="file"><strong>Choose PDF files</strong><span>or drag and drop them here · select two or more</span></label>
<input class="sr" type="file" id="file" accept="application/pdf,.pdf" multiple>
<div id="panel" hidden>
 <ul class="list" id="list" aria-label="PDF files to merge"></ul>
 <div class="row"><button class="btn" id="go" type="button">Merge PDFs</button></div>
 <div id="res" hidden><div class="row"><button class="btn" id="dl" type="button">Download merged PDF</button><span id="info" class="lbl"></span></div></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,items=[],out,render;
render=T.fileList($('list'),items,function(){$('res').hidden=true;if(!items.length)$('panel').hidden=true});
T.drop($('drop'),$('file'),function(f){var bad=0;
 f.forEach(function(fl){if(fl.type==='application/pdf'||/\.pdf$/i.test(fl.name))items.push({file:fl});else bad++});
 render();$('panel').hidden=!items.length;$('res').hidden=true;
 T.status($('msg'),bad?bad+' file(s) skipped because they are not PDFs.':'',bad?'warn':'')});
$('go').addEventListener('click',async function(){
 if(items.length<2){T.status($('msg'),'Add at least two PDF files to merge.','err');return}
 var btn=this;btn.disabled=true;$('res').hidden=true;
 try{var doc=await PDFLib.PDFDocument.create(),total=0;
  for(var i=0;i<items.length;i++){T.status($('msg'),'Merging file '+(i+1)+' of '+items.length+'…');var src;
   try{src=await PDFLib.PDFDocument.load(await items[i].file.arrayBuffer())}
   catch(e){throw new Error('"'+items[i].file.name+'" could not be read. It may be password-protected or damaged.')}
   var pages=await doc.copyPages(src,src.getPageIndices());pages.forEach(function(p){doc.addPage(p)});total+=pages.length}
  var bytes=await doc.save();out=new Blob([bytes],{type:'application/pdf'});
  $('info').textContent=total+' pages · '+T.fmtBytes(out.size);$('res').hidden=false;T.status($('msg'),'Merged successfully.','ok')
 }catch(e){T.status($('msg'),e.message||'Could not merge these files.','err')}
 btn.disabled=false});
$('dl').addEventListener('click',function(){if(out)T.download(out,'merged.pdf')});
})();''',
 steps=['Choose two or more PDF files.','Use the arrows to put the files in the order you want.','Press Merge PDFs.','Download the merged PDF.'],
 faqs=[('Can I merge password-protected PDFs?','No. Remove the password in your PDF viewer first, then merge. The tool will tell you which file could not be read.'),
  ('Are my documents uploaded?','No. Merging runs entirely in your browser.'),
  ('Will the original files change?','No. Your originals are not modified. A new merged file is created.')],
 related=['pdf-splitter','image-to-pdf','image-compressor']),

dict(slug='pdf-splitter', name='PDF Splitter', cat='pdf-tools',
 icon='<path d="M6 3h8l4 4v14H6z"/><path d="M3 12h18" stroke-dasharray="3 2"/>',
 title='PDF Splitter – Extract Pages from a PDF Online | ToolNest',
 desc='Extract pages or page ranges from a PDF into a new file. Enter ranges like 1-3, 5, 8-10 and download. Runs in your browser.',
 short='Extract pages into a new PDF',
 kw='split extract pages pdf range separate cut',
 intro='Pull out the pages you need from a PDF and save them as a new file. Enter single pages, ranges or both. The document is processed on your device and is not uploaded.',
 libs=['pdf-lib.min.js'],
 ui='''<label class="drop" id="drop" for="file"><strong>Choose a PDF file</strong><span>or drag and drop it here</span></label>
<input class="sr" type="file" id="file" accept="application/pdf,.pdf">
<div id="panel" hidden>
 <p class="lbl">File: <span id="fname"></span> · <span id="pages"></span> pages</p>
 <div class="field"><label for="range">Pages to extract</label><input type="text" id="range" placeholder="Example: 1-3, 5, 8-10" autocomplete="off"></div>
 <div class="row"><button class="btn" id="go" type="button">Extract pages</button></div>
 <div id="res" hidden><div class="row"><button class="btn" id="dl" type="button">Download extracted PDF</button><span id="info" class="lbl"></span></div></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,file,src,n=0,out;
function parse(s,n){var res=[],parts=s.split(',');
 for(var i=0;i<parts.length;i++){var t=parts[i].trim();if(!t)continue;var m=/^(\d+)(?:\s*-\s*(\d+))?$/.exec(t);
  if(!m)throw new Error('"'+t+'" is not a valid page or range. Use a format like 1-3, 5, 8-10.');
  var a=+m[1],b=m[2]?+m[2]:a;
  if(a<1||b<1||a>n||b>n)throw new Error('Page numbers must be between 1 and '+n+'. Problem: "'+t+'".');
  if(a>b)throw new Error('The range "'+t+'" goes backwards. Write it as '+b+'-'+a+'.');
  for(var p=a;p<=b;p++)res.push(p-1)}
 if(!res.length)throw new Error('Enter at least one page or range.');return res}
window.__parseRanges=parse;
T.drop($('drop'),$('file'),async function(f){var fl=f[0];
 if(!(fl.type==='application/pdf'||/\.pdf$/i.test(fl.name))){T.status($('msg'),'Please choose a PDF file.','err');return}
 try{T.status($('msg'),'Reading PDF…');src=await PDFLib.PDFDocument.load(await fl.arrayBuffer());file=fl;n=src.getPageCount();
  $('fname').textContent=fl.name;$('pages').textContent=n;$('panel').hidden=false;$('res').hidden=true;T.status($('msg'),'')}
 catch(e){src=null;$('panel').hidden=true;T.status($('msg'),'This PDF could not be read. It may be password-protected or damaged.','err')}});
$('go').addEventListener('click',async function(){
 if(!src)return;var idx;
 try{idx=parse($('range').value,n)}catch(e){T.status($('msg'),e.message,'err');return}
 try{var doc=await PDFLib.PDFDocument.create(),pages=await doc.copyPages(src,idx);pages.forEach(function(p){doc.addPage(p)});
  var bytes=await doc.save();out=new Blob([bytes],{type:'application/pdf'});
  $('info').textContent=idx.length+' page(s) · '+T.fmtBytes(out.size);$('res').hidden=false;T.status($('msg'),'Pages extracted.','ok')
 }catch(e){T.status($('msg'),'Could not extract these pages.','err')}});
$('range').addEventListener('keydown',function(e){if(e.key==='Enter')$('go').click()});
$('dl').addEventListener('click',function(){if(out)T.download(out,T.baseName(file.name)+'-extract.pdf')});
})();''',
 steps=['Choose a PDF. The page count is shown.','Type the pages you want, for example 1-3, 5, 8-10.','Press Extract pages.','Download the new PDF.'],
 faqs=[('What range formats can I use?','Use single pages (5), ranges (2-6) or a mix separated by commas (1-3, 5, 8-10). Pages appear in the order you type them.'),
  ('Does it change my original PDF?','No. A new PDF is created from the pages you choose.'),
  ('Can it open protected PDFs?','Files that need a password cannot be read. Remove the password first and try again.')],
 related=['pdf-merger','image-to-pdf','image-compressor']),

dict(slug='qr-code-reader', name='QR Code Reader', cat='pdf-tools',
 icon='<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v1M14 21h3M21 18v3h-2M2 12h20"/>',
 title='QR Code Reader – Scan a QR Code from an Image | ToolNest',
 desc='Upload a picture that contains a QR code and read its content instantly. Copy the decoded text or link. Decoded locally in your browser.',
 short='Decode a QR code from an image',
 kw='qr scan read decode barcode image',
 intro='Upload a screenshot or photo that contains a QR code and see what it says. You can copy the decoded text or link. The picture is analysed in your browser and is not uploaded.',
 libs=['jsQR.js'],
 ui=DROP_IMG + '''
<div id="panel" hidden>
 <div class="preview"><img id="prev" alt="The uploaded image"></div>
 <div class="field"><label for="out">Decoded content</label><textarea id="out" class="prose" readonly rows="4"></textarea></div>
 <div class="row"><button class="btn" id="cp" type="button" data-copy="out">Copy result</button></div>
</div>''' + DONE,
 js=r'''(function(){var T=TN,$=T.$,url,OK=['image/jpeg','image/png','image/webp'];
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
})();''',
 steps=['Choose an image that contains a QR code, such as a screenshot or photo.','Wait a moment while the tool looks for the code.','Read the decoded text or link in the result box.','Press Copy result to copy it.'],
 faqs=[('Why is no QR code found?','The code may be blurry, cropped or too small. Use a clear image with the whole code and a quiet border around it.'),
  ('Is it safe to open decoded links?','Only open links from sources you trust. The tool shows the content as plain text and never opens it for you.'),
  ('Can it read barcodes?','No. This tool reads QR codes only.')],
 related=['qr-code-generator','image-resizer','base64-encoder-decoder']),
]
