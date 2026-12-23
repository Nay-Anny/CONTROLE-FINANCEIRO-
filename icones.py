# Troca SOMENTE os icones. Nao muda mais nada.
p = "www/index.html"
s = open(p, encoding="utf-8").read()
BLOCO = r'''<style>
.ic{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:32%;background:linear-gradient(180deg,var(--a),var(--b));vertical-align:middle;margin-right:4px;flex:none}
.ic svg{width:66%;height:66%;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.gear .ic{width:30px;height:30px;margin:0}
.ic.zap{background:#25d366;border-radius:50%}
.ic.zap svg{width:70%;height:70%;fill:#fff;stroke:none}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/js/fontawesome.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/js/brands.min.js"></script>
<script>
(function(){
var F='M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z';
var I={
'📅':3,
'📈':2,
'✅':['#69db7c','#2b8a3e','M5 13l4 4L19 7'],
'⏳':['#ffd43b','#e67700','M7 3h10M7 21h10M8 3c0 6 8 6 8 9s-8 3-8 9M16 3c0 6-8 6-8 9s8 3 8 9'],
'🎨':['#f783ac','#9c36b5','M12 3a9 9 0 100 18c2 0 1-3 3-4s6 1 6-5-4-9-9-9zM8 10h.01M12 7h.01M16 10h.01'],
'🧾':['#ffd75a','#e8930c','M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6'],
'🏪':['#63e6be','#099268','M4 10v10h16V10M3 10l2-6h14l2 6zM10 20v-6h4v6'],
'💸':['#ff8787','#c92a2a','M3 7h18v10H3zM12 9.5a2.5 2.5 0 100 5 2.5 2.5 0 000-5'],
'📊':['#91a7ff','#364fc7','M5 20V11M12 20V4M19 20v-6'],
'✏':['#ffa94d','#d9480f','M4 20l1-4L16 5l3 3L8 19z'],
'📝':['#ffb340','#e8590c','M6 3h9l4 4v14H6zM9 11h7M9 15h7'],
'📂':['#4dd4ac','#087f5b','M5 4h14v16l-7-4-7 4z'],
'📁':['#69b7ff','#1864ab',F],
'🗑':['#ff8787','#c92a2a','M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5'],
'⚙':['#adb5bd','#495057','M4 7h9M17 7h3M4 17h3M11 17h9M15 4v6M9 14v6'],
'☁':['#74c0fc','#1971c2','M7 18a4 4 0 010-8 6 6 0 0111-1 4.5 4.5 0 010 9zM12 16v-5M9.5 13l2.5-2.5 2.5 2.5'],
'👁':['#b197fc','#6741d9','M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 100 6 3 3 0 000-6'],
'⬇':['#ff922b','#d9480f','M12 4v11M7 11l5 5 5-5M5 20h14'],
'💬':1,
'🖨':['#91a7ff','#364fc7','M7 8V3h10v5M7 17H4V8h16v9h-3M7 14h10v7H7z'],
'🧹':['#f783ac','#c2255c','M14 4l6 6-9 10H7l-4-4zM9 10l6 6M11 20h10'],
'📋':['#ffd43b','#e67700','M9 4h6v3H9zM9 5H5v16h14V5h-4M9 12h6M9 16h6'],
'📎':['#66d9e8','#0b7285','M20 11l-8 8a5 5 0 01-7-7l9-9a3.5 3.5 0 015 5l-9 9a2 2 0 01-3-3l8-8'],
'✨':['#e599f7','#9c36b5','M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z'],
'📤':['#63e6be','#099268','M12 15V4M7 9l5-5 5 5M5 14v6h14v-6']};
var re=new RegExp('('+Object.keys(I).join('|')+')\\uFE0F?','u');
function node(k){
 var v=I[k], t=document.createElement('template');
 if(k==='📅'){ t.innerHTML='<span class="ic lucro"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3" style="stroke:#fff;fill:none"/><path d="M3 10h18" style="stroke:#ffc928;stroke-width:3"/><path d="M8 3v4M16 3v4" style="stroke:#fff"/><g fill="#ffc928" stroke="none"><rect x="7" y="13" width="3" height="3" rx=".6"/><rect x="14" y="13" width="3" height="3" rx=".6"/><rect x="10.5" y="16.5" width="3" height="2.5" rx=".6"/></g></svg></span>'; return t.content.firstChild; }
 if(k==='📈'||k==='📊'){ t.innerHTML='<span class="ic lucro"><svg viewBox="0 0 24 24"><g fill="#ffc928" stroke="none"><rect x="3" y="15" width="4" height="6" rx="1"/><rect x="10" y="12" width="4" height="9" rx="1"/><rect x="17" y="9" width="4" height="12" rx="1"/></g><path d="M3 11l6-5 4 2 7-5M15 3h5v5" style="stroke:#fff;stroke-width:2;fill:none"/></svg></span>'; return t.content.firstChild; }
 t.innerHTML = v===1 ? '<span class="ic zap"><i class="fa-brands fa-whatsapp"></i></span>'
  : '<span class="ic" style="--a:'+v[0]+';--b:'+v[1]+'"><svg viewBox="0 0 24 24"><path d="'+v[2]+'"/></svg></span>';
 return t.content.firstChild;
}
function troca(){
 var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT), L=[];
 while(w.nextNode()){var n=w.currentNode; if(re.test(n.nodeValue) && (n.parentElement.closest('button') || (/📈|📅/.test(n.nodeValue) && n.parentElement.closest('h2')))) L.push(n);}
 L.forEach(function(n){var f=document.createDocumentFragment();
  n.nodeValue.split(re).forEach(function(x,i){ if(i%2) f.append(node(x)); else if(x) f.append(x); });
  n.replaceWith(f);});
}
troca();
new MutationObserver(troca).observe(document.body,{childList:true,subtree:true,characterData:true});
})();
</script>
<style>.ic.lucro{width:30px;height:30px;background:linear-gradient(160deg,#34343a,#0b0b0d);box-shadow:inset 0 0 0 1px #ffc928,0 3px 8px #0009}.ic.lucro svg{width:74%;height:74%}</style>
'''
i = s.rfind("</body>")
if "ic lucro" not in s and i >= 0:
    s = s[:i] + BLOCO + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("icones ok")
