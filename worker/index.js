// Il Contribuente — worker del sito (Mario, 27/11/2026; aggiornato 15/12/2026).
// 1) Chi apre il vecchio indirizzo (*.workers.dev) o www.ilcontribuente.com
//    viene portato con un redirect 301 su https://ilcontribuente.com, stessa pagina.
// 2) Le pagine .html (indirizzi ufficiali in canonical e sitemap) rispondono 200
//    direttamente, senza il redirect automatico di Cloudflare verso l'indirizzo
//    senza .html (che con il canonical .html creava un giro di redirect per Google).
// 3) Chi apre http://ilcontribuente.com viene portato su https, stessa pagina (301).
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname.endsWith(".workers.dev") || url.hostname === "www.ilcontribuente.com"
        || (url.hostname === "ilcontribuente.com" && url.protocol === "http:")) {
      url.protocol = "https:";
      url.hostname = "ilcontribuente.com";
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    const p = url.pathname;
    if (p.endsWith(".html")) {
      const alt = new URL(url);
      alt.pathname = p.endsWith("/index.html") ? p.slice(0, -10) : p.slice(0, -5);
      const res = await env.ASSETS.fetch(new Request(alt.toString(), request));
      if (res.status === 200) return res;
    }
    return env.ASSETS.fetch(request);
  },
};
