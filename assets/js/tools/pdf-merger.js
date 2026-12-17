/* ToolNest – PDF Merger. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,items=[],out,render;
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
})();
