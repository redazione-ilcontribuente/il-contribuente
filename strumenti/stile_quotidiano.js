/* NUOVO STILE QUOTIDIANO (Mario, 26/12/2026) — script fisso: copiarlo IDENTICO ogni giorno, mai toglierlo né modificarlo. Lo rimette strumenti/stile_quotidiano.py */
(function(){
var D=document,W=window,GRANDE=function(){return innerWidth>1100;};
function $(s,r){return (r||D).querySelector(s);}
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s));}
function tocco(el){el.addEventListener('touchstart',function(){el.classList.add('tocco');},{passive:true});['touchend','touchcancel'].forEach(function(e){el.addEventListener(e,function(){setTimeout(function(){el.classList.remove('tocco');},350);},{passive:true});});}

/* «Cosa succede oggi»: solo il luogo o il tema, senza «tutto il giorno», «da stanotte»… */
$$('.agenda-box .agenda-time').forEach(function(s){s.textContent=s.textContent.split(' · ')[0];});

/* «In poche parole» delle notizie a due versioni con lo stesso sfondo degli altri */
$$('.duel-fact').forEach(function(f){var l=$('.duel-fact-label',f);if(l&&/in poche parole/i.test(l.textContent))f.classList.add('ipp-duel');});

/* Approfondimenti fissi: numeri dalla card «Conflitti nel mondo» e ora di uscita del giornale */
(function(){var box=$('#approfondimenti-box');if(!box)return;
var mc=$('.market-card-conflitti');if(mc){var v=$('.market-value',mc),d=$('.market-delta',mc),n=$('.ap-num',box),l=$('.ap-num-lab',box);if(v&&n)n.textContent=v.textContent.trim();if(d&&l)l.textContent=d.textContent.trim();}
var M=['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'];
var p=(D.body.getAttribute('data-published')||'').match(/(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/),em=$('.ap-head em',box);
if(p&&em)em.textContent='aggiornato alle '+parseInt(p[4],10)+':'+p[5]+' del '+parseInt(p[3],10)+' '+M[parseInt(p[2],10)-1]+' '+p[1];
/* Termine del giorno anche nel riquadro (telefono e tablet) */
var tb=$$('.side-col .sidebar-block').filter(function(b){return $('.sidebar-term-name',b);})[0];
if(tb&&!$('.ap-term',box)){var a=D.createElement('a');a.className='ap-term';a.href=($('.sidebar-mini-link',tb)||{}).getAttribute?$('.sidebar-mini-link',tb).getAttribute('href'):'glossario/glossario.html';
a.innerHTML='<span class="ap-kicker">Termine del giorno</span><b></b> <span class="ap-term-def"></span> <span class="ap-go">Tutti i termini →</span>';
$('b',a).textContent=$('.sidebar-term-name',tb).textContent.trim();$('.ap-term-def',a).textContent=$('.sidebar-term-def',tb).textContent.trim();box.appendChild(a);}
})();

/* Card dei prezzi: scorrono da sole, con le frecce e il trascinamento */
(function(){var r=$('.market-bar-inner');if(!r||$('.mb-wrap'))return;
var wrap=D.createElement('div');wrap.className='mb-wrap';wrap.innerHTML='<button class="mb-arrow mb-prev" type="button" aria-label="Card precedenti">‹</button><div class="mb-scroller"></div><button class="mb-arrow mb-next" type="button" aria-label="Card successive">›</button>';
r.parentNode.insertBefore(wrap,r);var sc=$('.mb-scroller',wrap);sc.appendChild(r);
$$('.market-card',r).forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');k.setAttribute('tabindex','-1');k.classList.add('clone');r.appendChild(k);});
var b=$('.market-card-bitcoin:not(.clone)',r),bc=$('.market-card-bitcoin.clone',r);
if(b&&bc&&W.MutationObserver)new MutationObserver(function(){$$('.market-card-bitcoin.clone',r).forEach(function(x){x.innerHTML=b.innerHTML;});}).observe(b,{subtree:true,childList:true,characterData:true});
/* Movimento continuo senza fine (Mario, 26/12/2026: «devono muoversi sempre e su tutti i dispositivi»):
   niente scorrimento nativo, la fila si sposta con transform e ricomincia da sola; trascinamento col dito/mouse e frecce. */
var off=0,vel=0,trasc=false,x0=0,o0=0,mosso=0,ripresa=0,ultX=0,ultT=0,metà=0;
function misura(){var o=$('.market-card:not(.clone)',r),k=$('.market-card.clone',r);metà=(o&&k)?(k.offsetLeft-o.offsetLeft):r.scrollWidth/2;var g=0;while(metà>0&&r.scrollWidth-metà<sc.clientWidth+40&&g<6){g++;$$('.market-card:not(.clone)',r).forEach(function(c){var x=c.cloneNode(true);x.setAttribute('aria-hidden','true');x.setAttribute('tabindex','-1');x.classList.add('clone','clone-extra');r.appendChild(x);});}}
function giro(){if(metà>0){off=((off%metà)+metà)%metà;}r.style.transform='translate3d('+(-off)+'px,0,0)';}
function passo(now){if(!metà)misura();if(!trasc){if(Math.abs(vel)>0.05){off+=vel;vel*=0.94;}else if(!D.hidden&&now>ripresa){off+=0.5;}}giro();requestAnimationFrame(passo);}
requestAnimationFrame(passo);W.addEventListener('resize',function(){misura();giro();});W.addEventListener('load',function(){misura();});
sc.addEventListener('pointerdown',function(e){trasc=true;mosso=0;vel=0;x0=ultX=e.clientX;ultT=performance.now();o0=off;},{passive:true});
W.addEventListener('pointermove',function(e){if(!trasc)return;var dx=e.clientX-x0;mosso=Math.max(mosso,Math.abs(dx));off=o0-dx;var n=performance.now();if(n>ultT){vel=-(e.clientX-ultX)/Math.max(1,(n-ultT)/16);}ultX=e.clientX;ultT=n;},{passive:true});
function lascia(){if(!trasc)return;trasc=false;if(Math.abs(vel)>40)vel=vel>0?40:-40;ripresa=performance.now()+1500;}
W.addEventListener('pointerup',lascia);W.addEventListener('pointercancel',lascia);
sc.addEventListener('click',function(e){if(mosso>6){e.preventDefault();e.stopPropagation();}},true);
sc.addEventListener('dragstart',function(e){e.preventDefault();});
sc.addEventListener('wheel',function(e){var d=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:0;if(d){e.preventDefault();off+=d;ripresa=performance.now()+1500;}},{passive:false});
function sposta(d){vel=0;var target=off+d*Math.max(160,sc.clientWidth*0.6),start=off,t0=performance.now();ripresa=t0+1800;trasc=true;
(function anim(n){var k=Math.min(1,(n-t0)/350);k=1-Math.pow(1-k,3);off=start+(target-start)*k;giro();if(k<1)requestAnimationFrame(anim);else{trasc=false;}})(t0);}
$('.mb-prev',wrap).addEventListener('click',function(){sposta(-1);});$('.mb-next',wrap).addEventListener('click',function(){sposta(1);});
})();

/* Colonna di destra (solo schermi grandi): sponsor, notizie di oggi e fatti della settimana */
(function(){var sc=$('.side-col');if(!sc)return;
var tb=$$('.sidebar-block',sc).filter(function(b){return $('.sidebar-term-name',b);})[0];
var sp=$$('.partner-box').filter(function(b){return !b.classList.contains('partner-box-confronto')&&!b.classList.contains('partner-box-disagio')&&!b.classList.contains('sp-side');})[0];
var dopo=tb||$('.sidebar-block',sc);
function aggiungi(el){if(dopo&&dopo.parentNode){dopo.parentNode.insertBefore(el,dopo.nextSibling);dopo=el;}else sc.appendChild(el);}
if(sp&&!$('.sp-block',sc)){sp.classList.add('sp-top');var k=sp.cloneNode(true);k.classList.remove('sp-top');k.classList.add('sp-side');var bl=D.createElement('div');bl.className='sidebar-block sp-block';bl.innerHTML='<div class="sidebar-kicker">Spazio partner</div>';bl.appendChild(k);aggiungi(bl);}
function voce(sez,tit,img,href){var a=D.createElement('a');a.className='sm-item';a.href=href;a.innerHTML='<span class="sm-img"></span><span class="sm-txt"><span class="sm-sez"></span><span class="sm-tit"></span></span>';
$('.sm-sez',a).textContent=sez;$('.sm-tit',a).textContent=tit;if(img){var i=D.createElement('img');i.alt='';i.loading='lazy';i.setAttribute('referrerpolicy','no-referrer');i.setAttribute('data-src',img.getAttribute('src'));var oe=img.getAttribute('onerror');if(oe)i.setAttribute('data-onerror',oe);$('.sm-img',a).appendChild(i);}tocco(a);return a;}
if(!$('.sm-oggi',sc)){var bl2=D.createElement('div');bl2.className='sidebar-block sm-block sm-oggi';bl2.innerHTML='<div class="sidebar-kicker">Le notizie di oggi</div>';
var nomi={};$$('.toc-links a').forEach(function(a){nomi[(a.getAttribute('href')||'').replace('#','')]=a.textContent.trim().replace('Intelligenza Artificiale','IA');});
$$('.main-col > .section').forEach(function(s){var id=s.id;if(!nomi[id])return;
var du=$(':scope > .duel',s);
if(du){var t=$('.section-title',s);bl2.appendChild(voce(nomi[id],t?t.textContent.trim():'',$('.duel-side img',du),'#'+id));}
$$('.articles > .article',s).forEach(function(a){var h=$('h3',a);bl2.appendChild(voce(nomi[id],h?h.textContent.trim():'',$('img',a),'#'+(a.id||id)));});});
aggiungi(bl2);}
if(!$('.sm-sett',sc)&&W.fetch){fetch('/settimana/fatti.html',{cache:'no-cache'}).then(function(r){return r.ok?r.text():'';}).then(function(h){if(!h)return;var doc=new DOMParser().parseFromString(h,'text/html');var bl3=D.createElement('div');bl3.className='sidebar-block sm-block sm-sett';bl3.innerHTML='<div class="sidebar-kicker">I fatti della settimana</div><div class="sm-dates"></div>';
var wd=doc.querySelector('.week-dates');$('.sm-dates',bl3).textContent=wd?wd.textContent.trim():'';
[].slice.call(doc.querySelectorAll('section.week-block')).forEach(function(b){var h2=b.querySelector('h2'),ins=b.querySelector('.in-short');var tx=ins?ins.textContent.replace(/In poche parole/i,'').trim():'';bl3.appendChild(voce(h2?h2.textContent.trim():'',tx,b.querySelector('img'),'/settimana/fatti.html'));});
var l=D.createElement('a');l.className='sidebar-mini-link';l.href='/settimana/fatti.html';l.textContent='Leggi la settimana →';bl3.appendChild(l);aggiungi(bl3);carica();}).catch(function(){});}
function carica(){if(!GRANDE())return;$$('.sm-img img[data-src]').forEach(function(i){var oe=i.getAttribute('data-onerror');if(oe)i.setAttribute('onerror',oe);i.src=i.getAttribute('data-src');i.removeAttribute('data-src');});}
carica();addEventListener('resize',carica);
/* la colonna segue la lettura */
if(!$('.sc-in',sc)){var inn=D.createElement('div');inn.className='sc-in';while(sc.firstChild)inn.appendChild(sc.firstChild);sc.appendChild(inn);}
var g=$('.page-grid');function segui(){if(!GRANDE()||!g){sc.style.transform='';return;}var gr=g.getBoundingClientRect(),max=g.offsetHeight-sc.offsetHeight;sc.style.transform='translateY('+Math.min(Math.max(12-gr.top,0),Math.max(max,0))+'px)';}
addEventListener('scroll',segui,{passive:true});addEventListener('resize',segui);segui();
})();

/* effetti al tocco su telefono e tablet */
$$('.sez-nav a,.partner-card,.ap-item,.toc-dashboard-card').forEach(tocco);

/* mappamondo: se non si carica, lo spazio vuoto sparisce e il titolo resta centrato */
setTimeout(function(){var g=$('.geo3d-index .geo3d-mini-globe');if(g&&!g.querySelector('canvas'))g.style.display='none';},6000);
/* Mappa delle notizie a schermo intero: pulsante «Torna al giornale», tasto Indietro del telefono e niente zoom che blocca (Mario, 26/12/2026).
   ATTENZIONE: chiudendo la mappa NON usare history.back(): annulla lo scorrimento verso la notizia cliccata (bug del 26/12/2026). */
(function(){var ov=$('#geo3dOverlay');if(!ov||$('.geo3d-back',ov))return;
var bk=D.createElement('button');bk.type='button';bk.className='geo3d-back';bk.innerHTML='&larr; Torna al giornale';ov.appendChild(bk);
var meta=$('meta[name="viewport"]'),orig=meta?meta.getAttribute('content'):'',aperto=false;
function chiudi(){var c=$('#geo3dClose');if(c)c.click();}
bk.addEventListener('click',chiudi);
new MutationObserver(function(){var o=ov.classList.contains('is-open');
if(o&&!aperto){aperto=true;if(meta)meta.setAttribute('content','width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no');try{history.pushState({geo3d:1},'');}catch(e){}}
else if(!o&&aperto){aperto=false;if(meta)meta.setAttribute('content',orig);try{if(history.state&&history.state.geo3d){history.replaceState(null,'',location.href);}}catch(e){}}
}).observe(ov,{attributes:true,attributeFilter:['class']});
W.addEventListener('popstate',function(){if(aperto)chiudi();});
})();
})();
