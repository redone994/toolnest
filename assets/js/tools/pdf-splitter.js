/* ToolNest – PDF Splitter. Runs entirely in the browser. */
(function(){var T=TN,$=T.$,file,src,n=0,out;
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
})();
