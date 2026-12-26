/* «Condividi» sotto ogni articolo e in fondo a ogni pagina de Il Contribuente (Mario, 26/12/2026). File fisso: non modificare senza richiesta di Mario. */
(function(){var D=document,W=window;
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s));}
var ed=(D.body.getAttribute('data-edition')||'').trim();
/* link di un giorno passato: apre l'edizione in archivio sullo stesso articolo */
try{var q=new URLSearchParams(location.search).get('ed');var arch=/\/rassegne\//.test(location.pathname);
if(q&&/^\d{4}-\d{2}-\d{2}$/.test(q)&&!arch&&ed&&q<ed){location.replace('/rassegne/'+q+'.html'+location.hash);return;}}catch(e){}
var SVG={wa:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.7-.3-1.5-.7-2.2-1.4-.6-.5-1-1.2-1.2-1.4-.1-.2 0-.4.1-.5l.4-.4.2-.4v-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 2.2.9 2.6.7 3.1.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
fb:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 21v-7h2.4l.4-2.8h-2.8V9.4c0-.8.2-1.4 1.4-1.4h1.5V5.5c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v1.8H8V14h2.2v7h3.3z"/></svg>',
tg:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.5 4.3 18.4 19c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.1c-.2.2-.5.4-.9.4l.3-4.7 8.6-7.8c.4-.3-.1-.5-.6-.2L6.7 12.9l-4.6-1.4c-1-.3-1-1 .2-1.5l17.9-6.9c.8-.3 1.6.2 1.3 1.2z"/></svg>',
x:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.8-6.3L5.4 21H2.3l7.2-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/></svg>',
em:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
ln:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
sh:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3v12M7 8l5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>'};
function base(){return location.origin.indexOf('http')===0&&!/localhost|127\./.test(location.hostname)?location.origin:'https://ilcontribuente.com';}
var P=location.pathname,PRIMA=(P==='/'||/\/index\.html$/.test(P))&&!/\/rassegne\//.test(P);
function indirizzo(id){var b=base();if(PRIMA&&ed)return b+'/?ed='+ed+(id?'#'+id:'');var p=P.replace(/index\.html$/,'');return b+p+(id?'#'+id:'');}
function riga(id,titolo){var url=indirizzo(id),u=encodeURIComponent(url),t=encodeURIComponent(titolo+' — Il Contribuente');
var d=D.createElement('div');d.className='cd-share';
d.innerHTML='<span class="cd-lbl">Condividi</span>'+
(navigator.share?'<button type="button" class="cd-b cd-nat" aria-label="Condividi">'+SVG.sh+'</button>':'')+
'<a class="cd-b cd-wa" target="_blank" rel="noopener" aria-label="Condividi su WhatsApp" href="https://wa.me/?text='+t+'%20'+u+'">'+SVG.wa+'</a>'+
'<a class="cd-b cd-fb" target="_blank" rel="noopener" aria-label="Condividi su Facebook" href="https://www.facebook.com/sharer/sharer.php?u='+u+'">'+SVG.fb+'</a>'+
'<a class="cd-b cd-tg" target="_blank" rel="noopener" aria-label="Condividi su Telegram" href="https://t.me/share/url?url='+u+'&text='+t+'">'+SVG.tg+'</a>'+
'<a class="cd-b cd-x" target="_blank" rel="noopener" aria-label="Condividi su X" href="https://twitter.com/intent/tweet?url='+u+'&text='+t+'">'+SVG.x+'</a>'+
'<a class="cd-b cd-em" aria-label="Condividi via email" href="mailto:?subject='+t+'&body='+u+'">'+SVG.em+'</a>'+
'<button type="button" class="cd-b cd-ln" aria-label="Copia link">'+SVG.ln+'</button><span class="cd-ok" aria-live="polite"></span>';
var n=d.querySelector('.cd-nat');if(n)n.addEventListener('click',function(){navigator.share({title:titolo,text:titolo+' — Il Contribuente',url:url}).catch(function(){});});
d.querySelector('.cd-ln').addEventListener('click',function(){var ok=d.querySelector('.cd-ok');function fatto(){ok.textContent='Link copiato!';setTimeout(function(){ok.textContent='';},2200);}
if(navigator.clipboard)navigator.clipboard.writeText(url).then(fatto,function(){prompt('Copia il link:',url);});else prompt('Copia il link:',url);});
return d;}
function testo(el){return el?el.textContent.replace(/\s+/g,' ').trim():'';}
$$('.section .article[id]').forEach(function(a){if(a.querySelector('.cd-share'))return;a.appendChild(riga(a.id,testo(a.querySelector('h3'))||'Il Contribuente'));});
$$('.section > .duel').forEach(function(du){var s=du.closest('.section');if(!s||!s.id||du.querySelector(':scope > .cd-share'))return;
var t=testo(s.querySelector('.section-title'))||testo(du.querySelector('.duel-headline'));du.appendChild(riga(s.id,t));});
if(!D.querySelector('.cd-share')&&!/\/spazioPartner\//.test(P)){var h=D.querySelector('h1');var t=testo(h)||D.title.replace(/\s*[—|-]\s*Il Contribuente.*$/,'');var r=riga('',t);r.classList.add('cd-pagina');var f=D.getElementById('ic-foot');var w=D.createElement('div');w.className='cd-pagina-wrap';w.appendChild(r);if(f)f.parentNode.insertBefore(w,f);else D.body.appendChild(w);}
})();
