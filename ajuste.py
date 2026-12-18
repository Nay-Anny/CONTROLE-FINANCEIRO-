p = "www/index.html"
s = open(p, encoding="utf-8").read()
if "const NATIVO" in s:
    print("ja ajustado")
else:
    H = r'''/* ---- APK (Capacitor): salvar e compartilhar arquivos de verdade ---- */
const NATIVO = !!(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform());
function plug(n){ const C = window.Capacitor; return (C.Plugins && C.Plugins[n]) || (C.registerPlugin ? C.registerPlugin(n) : null); }
function abrirZap(u){ if (NATIVO) window.location.href = u; else window.open(u, '_blank'); }
async function enviarB64(nome, b64, texto){
  try {
    const r = await plug('Filesystem').writeFile({path: nome, data: b64, directory: 'CACHE'});
    await plug('Share').share({title: nome, text: texto || '', url: r.uri, dialogTitle: 'Enviar arquivo'});
    return true;
  } catch (e) {
    const m = String((e && (e.message || e)) || '').toLowerCase();
    if (m.includes('cancel')) return true;
    toast('Não consegui abrir o compartilhar: ' + ((e && e.message) || e));
    return false;
  }
}
async function salvarB64(nome, b64){
  const FS = plug('Filesystem');
  try { await FS.requestPermissions(); } catch (e) {}
  const tent = [['EXTERNAL_STORAGE', 'Download/ControleFinanceiro/', 'Download/ControleFinanceiro'], ['DOCUMENTS', 'ControleFinanceiro/', 'Documentos/ControleFinanceiro']];
  let erro = '';
  for (const [dir, pre, rotulo] of tent) {
    try {
      await FS.writeFile({path: pre + nome, data: b64, directory: dir, recursive: true});
      toast('PDF salvo em ' + rotulo);
      return true;
    } catch (e) { erro = (e && e.message) || String(e); }
  }
  toast('Não deu para salvar (' + erro + '). Escolha onde guardar na próxima tela.');
  await new Promise(r => setTimeout(r, 2500));
  await enviarB64(nome, b64);
  return false;
}
function pdfBase64(){ return pdfAtual.dataUri.split(',')[1]; }
const enviarNativo = t => enviarB64(pdfAtual.nome, pdfBase64(), t);
const baixarNativo = () => salvarB64(pdfAtual.nome, pdfBase64());
'''
    def rep(a, b):
        global s
        if s.count(a) != 1:
            print("AVISO: trecho nao encontrado:", a[:40])
            return
        s = s.replace(a, b)
    rep("let pdfAtual = null; // {blob, url, nome, file}\n", "let pdfAtual = null; // {blob, url, nome, file}\n" + H)
    rep("function baixarDireto(){\n", "function baixarDireto(){\n  if (NATIVO) { baixarNativo(); return; }\n")
    rep("async function baixarPDF(){\n  if (!pdfAtual) return;\n", "async function baixarPDF(){\n  if (!pdfAtual) return;\n  if (NATIVO) { await baixarNativo(); return; }\n")
    rep("async function compartilharPDF(){\n  if (!pdfAtual) return false;\n", "async function compartilharPDF(){\n  if (!pdfAtual) return false;\n  if (NATIVO) return await enviarNativo('Nota do cliente');\n")
    rep("  const fallback=()=>{baixarPDF();window.open(", "  if(NATIVO){enviarNativo(msg).then(ok=>{if(!ok)abrirZap('https://wa.me/'+tel+'?text='+encodeURIComponent(msg));});return;}\n  const fallback=()=>{baixarPDF();window.open(")
    rep("    window.open('https://wa.me/'+tel+'?text='+encodeURIComponent(msg),'_blank');}\n  else if(c('.exp'))exportarCSV();});", "    abrirZap('https://wa.me/'+tel+'?text='+encodeURIComponent(msg));}\n  else if(c('.exp'))exportarCSV();});")
    rep("  if(navigator.canShare&&navigator.canShare({files:[file]}))navigator.share({files:[file],title:'Financeiro'})", r"  if(NATIVO){enviarB64(file.name,btoa(unescape(encodeURIComponent('\ufeff'+L.join('\r\n')))),'Financeiro');return;}" + "\n  if(navigator.canShare&&navigator.canShare({files:[file]}))navigator.share({files:[file],title:'Financeiro'})")
    open(p, "w", encoding="utf-8").write(s)
    print("ajustado")
