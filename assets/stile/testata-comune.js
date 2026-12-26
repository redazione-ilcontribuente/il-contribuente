/* Testata comune de Il Contribuente (Mario, 26/12/2026). Non modificare senza richiesta di Mario. */
document.querySelectorAll('#ic-nav a').forEach(function(a){a.addEventListener('touchstart',function(){a.classList.add('tocco')},{passive:true});['touchend','touchcancel'].forEach(function(e){a.addEventListener(e,function(){setTimeout(function(){a.classList.remove('tocco')},350)},{passive:true})})});
/* un solo «Torna a Il Contribuente»: nasconde i doppioni fuori dalla testata (Mario, 26/12/2026) */
(function(){var t=document.querySelector('#ic-top .ic-back');if(!t)return;document.querySelectorAll('a').forEach(function(a){if(a===t||a.closest('#ic-top'))return;var x=(a.textContent||'').replace(/\s+/g,' ').trim();if(/^←\s*Torna a Il Contribuente$/.test(x))a.style.display='none';});})();
