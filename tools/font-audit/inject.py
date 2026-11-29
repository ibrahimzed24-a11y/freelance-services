import sys, pathlib, json
AUDIT_JS = """
<script>
window.addEventListener('load',function(){setTimeout(function(){
 var AR=/[\\u0600-\\u06FF]/; var rows={};
 document.querySelectorAll('body *').forEach(function(el){
   var txt=''; el.childNodes.forEach(function(n){if(n.nodeType===3)txt+=n.textContent});
   txt=txt.replace(/\\s+/g,' ').trim(); if(!txt)return;
   var cs=getComputedStyle(el);
   var key=[cs.fontFamily,cs.fontWeight,cs.fontStyle,cs.letterSpacing,cs.fontSize].join(' | ');
   var cls=(typeof el.className==='string')?el.className:'';
   var sel=el.tagName.toLowerCase()+(cls?'.'+cls.trim().split(/\\s+/).join('.'):'');
   if(!rows[key])rows[key]={count:0,sels:{},ar:0,lat:0,samples:[]};
   rows[key].count++;
   rows[key].sels[sel]=(rows[key].sels[sel]||0)+1;
   if(AR.test(txt))rows[key].ar++;else rows[key].lat++;
   if(rows[key].samples.length<3)rows[key].samples.push(txt.slice(0,28));
 });
 var pre=document.createElement('pre');pre.id='FONTAUDIT';
 pre.textContent=JSON.stringify(rows);
 document.body.appendChild(pre);
},900)});
</script>
"""
src = pathlib.Path(sys.argv[1])
dst = src.parent / '__audit__.html'
s = src.read_text(encoding='utf-8')
s = s.replace('</body>', AUDIT_JS + '</body>')
dst.write_text(s, encoding='utf-8')
print(dst)
