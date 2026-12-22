#!/usr/bin/env python3
"""Genera la web de Paz en Su Presencia — diseño celestial (noche + cielo + oro).
Editar aquí y ejecutar:  python build.py
"""
import json
from textos import ORACIONES, SOBRE, AVISO, PRIV, COOK, IA

DOM = "https://pazensupresencia.com"
ML_URL = "https://assets.mailerlite.com/jsonp/2819117/forms/205228704711837491/subscribe"
CDN = "https://payhip.com/cdn-cgi/image/format=auto,width=600/https://pe56d.s3.amazonaws.com/"
YT = "https://www.youtube.com/@PazEnSuPresenciaOficial"
YT_SUB = YT + "?sub_confirmation=1"
SPOTIFY = "https://open.spotify.com/intl-es/artist/4fGFrnjkPyAhubtV4lOs6Q"
TIENDA = "https://payhip.com/PazenSuPresencia"
CANCION_URL = "https://payhip.com/b/GI1dH"
AGUI_URL = "https://payhip.com/b/RtPIK"
VILLA_URL = "https://payhip.com/b/PDpwm"
ALBUM_URL = "https://payhip.com/b/gpvPw"
TONOS_URL = "https://payhip.com/b/GC106"
AMAZON_AUTOR = "https://www.amazon.com/author/pazensupresencia"
ETSY = "https://www.etsy.com/shop/PazEnSuPresencia"
REDES = json.load(open("redes.json"))
STRIPE = {
    "3": "https://buy.stripe.com/4gMaEWfn03HR5ty7QLdjO01",
    "5": "https://buy.stripe.com/9B6fZg1wa3HRcW01sndjO02",
    "10": "https://buy.stripe.com/9B65kC4Imdir09eb2XdjO03",
    "una": "https://buy.stripe.com/8x2cN42Ae2DN09e5IDdjO00",
    "portal": "https://billing.stripe.com/p/login/8x2cN42Ae2DN09e5IDdjO00",
}
EXT = 'target="_blank" rel="noopener"'

def red_svg(k):
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{REDES[k][1]}</svg>'

# ---------------- Productos ----------------
# clave: (etiqueta, título, texto, precio, url, imagen, grupo)
P = {
 "aguinaldos": ("Nuevo", "Novena de Aguinaldos 2026", "Para rezar en familia del 16 al 24 de diciembre: oraciones, gozos y villancicos. PDF imprimible.", "3,99", AGUI_URL, "/img/aguinaldos.webp", "Navidad"),
 "nochebuena": ("Nuevo", "Kit «Nochebuena en Familia 2026»", "Oraciones, el Evangelio y la bendición de la mesa para vivir la Nochebuena en casa. PDF imprimible.", "3,99", "/nochebuena", "/img/nochebuena.webp", "Navidad"),
 "villancico": ("Nuevo", "«La Virgen va de camino» · pack de descarga", "El villancico flamenco que se ha hecho viral: MP3, karaoke, letra para imprimir y fondo para el móvil.", "2,99", VILLA_URL, "/img/villancico-virgen-camino.webp", "Música"),
 "album": ("Nuevo", "Villancicos Flamencos 2026 · álbum MP3 + cancionero", "12 villancicos flamencos · 4,99 $", "4,99", ALBUM_URL, CDN+"o_1k9begvdj6hqt2s1el19s51tpm1j.jpg", "Música"),
 "tonos": ("Nuevo", "Tonos de Navidad flamencos", "12 tonos de villancico para tu móvil, Android y iPhone.", "2,99", TONOS_URL, "/img/tonos-navidad.webp", "Música"),
 "lamguad": ("Nuevo", "Láminas Virgen de Guadalupe", "7 láminas para imprimir y enmarcar, en A4 y carta.", "4,99", "https://payhip.com/b/tCrS3", CDN+"o_1k8r3mjljr8hc82ql2431iqe1a.jpg", "Láminas"),
 "lamnac": ("Nuevo", "Láminas del Nacimiento (6)", "6 ilustraciones del Nacimiento de Jesús para imprimir y enmarcar.", "4,99", "https://payhip.com/b/Mnsta", CDN+"o_1k9b6bhodjil1brp3f63851ml81g.jpg", "Láminas"),
 "packnav": ("Pack", "Pack Navidad en Familia 2026", "Adviento + Posadas + Calendario Litúrgico 2027 en un solo pack. Ahorras US$ 5,98.", "9,99", "https://payhip.com/b/LHAio", CDN+"o_1k8ag4v861ah81k5e18qeku51k737.png", "Packs"),
 "cancion": ("", "Canción personalizada", "Una canción hecha para tu familia: cumpleaños, bodas, bautizos, aniversarios.", "desde 27", CANCION_URL, "/img/cancion-navidad.webp", "Música"),
 "novena": ("", "Novena a la Virgen de Guadalupe", "Nueve días de oración en familia, del 3 al 11 de diciembre, en tu correo. PDF de 19 páginas.", "Gratis", "/#novena", "/img/novena-guadalupe.webp", "Navidad"),
 "cancionero": ("", "Cancionero de Villancicos", "14 villancicos de siempre con su letra, ilustrados, para cantar juntos en Nochebuena.", "4,99", "https://payhip.com/b/fGOsv", "/img/cancionero.webp", "Navidad"),
 "adviento": ("", "Adviento en Familia 2026", "Para rezar en casa las cuatro semanas de Adviento, con la corona.", "4,99", "https://payhip.com/b/OIwTy", CDN+"o_1k84dap6qk18q5j1jmr1ci73f81a.png", "Navidad"),
 "posadas": ("", "Las Posadas en Familia", "Nueve noches para vivirlas en casa, del 16 al 24 de diciembre.", "4,99", "https://payhip.com/b/oTbJD", CDN+"o_1k87d9chf7ec1g8k1t1v182d24d1p.png", "Navidad"),
 "reyes": ("", "Kit del Día de Reyes", "Bendición de la casa, carta a los Reyes y coronas para recortar.", "3,99", "https://payhip.com/b/1739n", CDN+"o_1k8bijrvir54kalk7ut6212f21k.png", "Navidad"),
 "calendario": ("", "Calendario Litúrgico 2027", "Fiestas, santos y tiempos de la Iglesia mes a mes. A4 y carta.", "5,99", "https://payhip.com/b/cb4JT", CDN+"o_1k853asshmm9ak177ha0t2jj1n.png", "Oración"),
 "rosario": ("", "Guía del Santo Rosario", "Los 20 misterios ilustrados, paso a paso, para rezar en familia.", "3,99", "https://payhip.com/b/hgU9H", CDN+"o_1k8cht1va6ob1vut1surqlfcr71a.png", "Oración"),
 "navidad": ("", "La Navidad de Jesús", "30 dibujos para colorear la historia de Belén.", "3,99", "https://payhip.com/b/Hcn9z", CDN+"o_1k87bh3641f4r56v1pnq1buf3551q.png", "Colorear"),
 "arca": ("", "Los animales del Arca de Noé", "30 dibujos para colorear en familia.", "3,99", "https://payhip.com/b/JEQ9q", CDN+"o_1k87h3hdu138r10ee1g2f15o3rac1q.png", "Colorear"),
 "mandalas": ("", "Mandalas de Paz", "30 mandalas cristianos con salmos, para momentos de calma.", "4,99", "https://payhip.com/b/aQ9t5", CDN+"o_1k894ahvd8dm1smc1ommqdb1cs21o.png", "Colorear"),
 "packcol": ("Pack", "Pack Colorear en Familia", "La Navidad de Jesús + Los animales del Arca de Noé: 60 dibujos.", "5,99", "https://payhip.com/b/qiPbU", CDN+"o_1k8ag6tolf101o6thl62mu14p67.png", "Packs"),
}
PACK_NAV = ("https://payhip.com/b/LHAio", CDN+"o_1k8ag4v861ah81k5e18qeku51k737.png")

def tarjeta(k):
    et, ti, tx, pr, url, img, _ = P[k]
    etq = f'<span class="etq">{et}</span>' if et else ""
    precio = pr if pr == "Gratis" else (f"desde US$ {pr[6:]}" if pr.startswith("desde ") else f"US$ {pr}")
    fuera = "" if url.startswith("/") else EXT
    return f'''<a class="prod" href="{url}" {fuera}>
 <div class="img">{etq}<span class="precio">{precio}</span><img src="{img}" alt="{ti}" loading="lazy" width="600" height="600"></div>
 <div class="cuerpo"><h3>{ti}</h3><p>{tx}</p><span class="comprar">Lo quiero →</span></div>
</a>'''

PACK = f'''<div class="pack">
 <a href="{PACK_NAV[0]}" {EXT}><img src="{PACK_NAV[1]}" alt="Pack Navidad en Familia" loading="lazy" width="600" height="600"></a>
 <div>
  <span class="ahorro">Ahorras US$ 5,98</span>
  <h3 style="font-size:clamp(1.6rem,3.4vw,2.2rem)">Pack Navidad en Familia</h3>
  <p style="color:#C9D2E8">Adviento + Posadas + Calendario Litúrgico 2027: todo lo que necesitas para vivir el Adviento y la Navidad en casa, en un solo pack.</p>
  <p style="font-size:1.6rem;font-weight:700;color:var(--oro2);margin-bottom:18px">US$ 9,99 <span class="tachado">US$ 15,97</span></p>
  <a class="btn b-oro" href="{PACK_NAV[0]}" {EXT}>Quiero el pack completo</a>
 </div>
</div>'''

CONFIANZA = '<div class="confianza"><span>Descarga inmediata en PDF</span><span>Imprime las veces que quieras</span><span>Pago seguro con tarjeta, Apple Pay o Google Pay</span><span>A4 y carta (EE. UU.)</span></div>'

# ---------------- Piezas comunes ----------------
MENU = [("/rezar-hoy.html", "Rezar hoy"), ("/regalo", "Regalo gratis"), ("/tienda.html", "Tienda"),
        ("/#musica", "Música"), ("/sobre-nosotros.html", "Nosotros")]

def cabecera():
    items = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in MENU)
    return f'''<div class="aviso solo-aguinaldos">🌟 Novena de Aguinaldos<span class="largo"> 2026 · Para rezar en familia del 16 al 24 de diciembre</span> · <a href="{AGUI_URL}" {EXT}>Descargar<span class="largo"> la novena (3,99 $)</span> →</a></div>
<header class="cab"><div class="w">
 <a class="logo" href="/"><img src="/img/logo-96.webp" alt="" width="46" height="46">Paz en Su Presencia</a>
 <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menú</button>
 <nav class="nav" id="nav" aria-label="Principal"><ul>{items}<li><a class="btn b-oro" href="/#circulo">Colabora</a></li></ul></nav>
</div></header>'''

def pie():
    return f'''<footer class="pie"><div class="w">
 <div class="cols">
  <div><a class="logo" href="/"><img src="/img/logo-96.webp" alt="" width="46" height="46">Paz en Su Presencia</a>
   <p style="margin-top:14px">Música cristiana original, oración y recursos católicos para rezar en familia. Hecho en España para todo el mundo hispano.</p></div>
  <div><h3>Explora</h3><ul><li><a href="/regalo">Regalo gratis</a></li><li><a href="/tienda.html">Tienda</a></li><li><a href="/rezar-hoy.html">La oración de hoy</a></li><li><a href="/#musica">Música</a></li><li><a href="/#circulo">Círculo de Paz</a></li><li><a href="/sobre-nosotros.html">Nosotros</a></li></ul></div>
  <div><h3>Síguenos</h3><ul><li><a href="{REDES['ig'][0]}" {EXT}>Instagram</a></li><li><a href="{REDES['fb'][0]}" {EXT}>Facebook</a></li><li><a href="{REDES['tt'][0]}" {EXT}>TikTok</a></li><li><a href="{REDES['th'][0]}" {EXT}>Threads</a></li><li><a href="{REDES['pi'][0]}" {EXT}>Pinterest</a></li><li><a href="{REDES['x'][0]}" {EXT}>X</a></li><li><a href="{REDES['bs'][0]}" {EXT}>Bluesky</a></li><li><a href="{YT_SUB}" {EXT}>YouTube</a></li><li><a href="{SPOTIFY}" {EXT}>Spotify</a></li><li><a href="mailto:hola@pazensupresencia.com">hola@pazensupresencia.com</a></li></ul></div>
 </div>
 <div class="legal"><span>© 2026 Paz en Su Presencia</span><span><a href="/aviso-legal.html">Aviso legal</a> · <a href="/privacidad.html">Privacidad</a> · <a href="/cookies.html">Cookies</a> · <a href="/uso-de-ia.html">Uso de IA</a></span></div>
</div></footer>
<div class="barra-movil"><a class="btn b-oro" href="/regalo" data-ir-regalo>🎁 Regalo gratis</a><a class="btn b-linea" href="/tienda.html">🛍️ Tienda</a></div>
<script>
(function(){{
 var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
 function cerrar(){{n.classList.remove('abierto');b.setAttribute('aria-expanded','false');b.textContent='Menú';}}
 b.addEventListener('click',function(){{var a=n.classList.toggle('abierto');b.setAttribute('aria-expanded',a);b.textContent=a?'Cerrar':'Menú';}});
 n.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',cerrar);}});
 document.querySelectorAll('.onda').forEach(function(e){{var n=+e.dataset.n||60,h=+e.dataset.h||30,s='';for(var i=0;i<n;i++){{var v=Math.abs(Math.sin(i*1.7)*Math.cos(i*.45));s+='<i style="height:'+Math.round(4+v*h)+'px"></i>';}}e.innerHTML=s;}});
 document.querySelectorAll('form.ml').forEach(function(f){{
  var btn=f.querySelector('button'),txtBtn=btn.textContent,err=f.querySelector('.error-ml');
  function verError(m,crudo){{
   if(crudo!==undefined)console.warn('MailerLite:',crudo);
   btn.disabled=false;btn.textContent=txtBtn;
   if(err){{err.textContent=m;err.hidden=false;}}
  }}
  f.addEventListener('submit',function(e){{
   e.preventDefault();
   if(f.querySelector('[name=web]').value)return;
   if(err)err.hidden=true;
   var em=f.querySelector('[type=email]'),ck=f.querySelector('[type=checkbox]');
   if(!em.value||em.value.indexOf('@')<1){{em.focus();return;}}
   if(!ck.checked){{ck.focus();ck.parentNode.style.color='#9B2C45';return;}}
   var d=new FormData(f);d.delete('web');d.append('ml-submit','1');d.append('anticsrf','true');
   btn.disabled=true;btn.textContent='Enviando…';
   function ok(){{f.parentNode.classList.add('enviado');}}
   function fallo(j){{
    var campos=j&&j.errors&&j.errors.fields,crudo=JSON.stringify((j&&(j.errors||j))||null);
    var malCorreo=!!(campos&&campos.email)||/email|correo/i.test(crudo||'');
    verError(malCorreo?'Ese correo no parece válido':'No hemos podido apuntarte. Prueba otra vez en un minuto.',j);
    if(malCorreo)em.focus();
   }}
   fetch('{ML_URL}',{{method:'POST',body:d}})
   .then(function(r){{return r.json();}})
   .then(function(j){{if(j&&j.success){{ok();}}else{{fallo(j);}}}})
   .catch(function(e2){{console.warn('MailerLite (respuesta no legible):',e2);fetch('{ML_URL}',{{method:'POST',body:d,mode:'no-cors'}}).then(ok).catch(function(e3){{verError('No hemos podido apuntarte. Prueba otra vez en un minuto.',e3);}});}});
  }});
 }});
 var tocado=false;
 ['wheel','touchstart','keydown'].forEach(function(ev){{addEventListener(ev,function(){{tocado=true;}},{{passive:true,once:true}});}});
 var ancla=location.hash?document.getElementById(location.hash.slice(1)):null;
 if(ancla){{
  if('scrollRestoration' in history)history.scrollRestoration='manual';
  var irAncla=function(){{
   if(tocado)return;
   var y=ancla.getBoundingClientRect().top+window.scrollY-86;
   try{{window.scrollTo({{top:y,behavior:'instant'}});}}catch(_){{window.scrollTo(0,y);}}
  }};
  irAncla();addEventListener('load',irAncla);setTimeout(irAncla,350);setTimeout(irAncla,900);
 }}
 var barra=document.querySelector('.barra-movil'),fnov=document.getElementById('form-regalo');
 var irNov=barra&&barra.querySelector('[data-ir-regalo]');
 if(irNov&&fnov){{
  irNov.addEventListener('click',function(e){{
   e.preventDefault();
   var y=fnov.getBoundingClientRect().top+window.scrollY-86;
   try{{window.scrollTo({{top:y,behavior:'smooth'}});}}catch(_){{window.scrollTo(0,y);}}
   setTimeout(function(){{if(Math.abs(window.scrollY-y)>40){{try{{window.scrollTo({{top:y,behavior:'instant'}});}}catch(_){{window.scrollTo(0,y);}}}}}},450);
   if(history.replaceState)history.replaceState(null,'','#form-regalo');
   var n=document.getElementById('form-regalo-n');
   if(n)setTimeout(function(){{try{{n.focus({{preventScroll:true}});}}catch(_){{n.focus();}}}},600);
  }});
 }}
 if(barra&&'IntersectionObserver' in window){{
  var tapan=[].slice.call(document.querySelectorAll('.cristal,.regalo'));
  if(tapan.length){{
   var obs=new IntersectionObserver(function(ents){{
    ents.forEach(function(en){{en.target.__dentro=en.isIntersecting;}});
    barra.classList.toggle('oculta',tapan.some(function(el){{return el.__dentro;}}));
   }},{{threshold:.2}});
   tapan.forEach(function(el){{obs.observe(el);}});
  }}
 }}
}})();
</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a708560c8d5b40fc872ec908e790fb5d"}}'></script><!-- End Cloudflare Web Analytics -->'''

def pagina(nombre, titulo, descripcion, cuerpo, ruta=None, extra="", og="og.jpg"):
    ruta = ruta if ruta is not None else ("/" if nombre == "index.html" else "/" + nombre)
    open(nombre, "w").write(f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<link rel="canonical" href="{DOM}{ruta}">
<meta name="theme-color" content="#07101F">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/outfit-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/outfit-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/estilo.css?v=10">
<script>/* Aguinaldos: se oculta solo desde el 25-12-2026 */if(new Date()<new Date(2026,11,25))document.documentElement.classList.add('con-aguinaldos')</script>
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Paz en Su Presencia">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:url" content="{DOM}{ruta}">
<meta property="og:image" content="{DOM}/img/{og}">
<meta name="twitter:card" content="summary_large_image">
{extra}
</head>
<body>
{cabecera()}
<main id="contenido">
{cuerpo}
</main>
{pie()}
</body>
</html>
''')

def formulario(id_, boton="Quiero mi regalo gratis"):
    return f'''<div class="cristal" id="{id_}">
 <form class="ml" novalidate>
  <label for="{id_}-n">Su nombre</label>
  <input id="{id_}-n" type="text" name="fields[name]" autocomplete="given-name" placeholder="Ej.: María">
  <label for="{id_}-e">Su correo electrónico</label>
  <input id="{id_}-e" type="email" name="fields[email]" autocomplete="email" required placeholder="sucorreo@ejemplo.com">
  <input type="text" name="web" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <label class="casilla"><input type="checkbox" required><span>Acepto recibir el regalo y otros correos de Paz en Su Presencia, y la <a href="/privacidad.html">política de privacidad</a>.</span></label>
  <button class="btn b-oro b-ancho b-regalo" type="submit">{boton}</button>
  <p class="error-ml" role="alert" hidden></p>
 </form>
 <div class="ok" role="status"><strong>¡Listo! En unos minutos les llega el regalo a su correo. Miren también en Promociones o Spam.</strong></div>
</div>'''

REGALO_LINEA = "Para rezar en familia junto a la puerta: qué significa 20+C+M+B+27, el rito paso a paso y un cartel para imprimir."
REGALO_SEC = f'''<section class="gf" id="regalo"><div class="rayos"></div><div class="w gf-w">
 <img class="gf-img" src="/img/regalo-reyes-2027.webp" alt="Portada del PDF Bendición de la casa, Día de Reyes 2027" width="720" height="1016" fetchpriority="high">
 <div class="gf-tit"><span class="gf-et">🎁 Regalo gratis</span><h1>Bendición de la casa <span class="gf-p">· </span><span class="nb">Día de Reyes 2027</span></h1></div>
 <p class="gf-linea">{REGALO_LINEA}</p>
 <div class="gf-form">{formulario("form-regalo")}</div>
</div></section>
<section class="gf-conf" aria-label="Por qué confiar"><div class="w"><ul>
 <li><span aria-hidden="true">▶</span>Más de 2.200 familias en YouTube</li>
 <li><span aria-hidden="true">🎁</span>Gratis y sin compromiso</li>
 <li><span aria-hidden="true">✉</span>Pueden darse de baja con un clic</li>
</ul></div></section>'''

# ---------------- Oración del día ----------------
OR_JS = "var OR=" + json.dumps(ORACIONES, ensure_ascii=False) + ";" + r'''
(function(){
 var d=new Date(),i=Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5)%OR.length,o=OR[i];
 var t=document.getElementById('or-tit'),x=document.getElementById('or-txt'),w=document.getElementById('or-wa'),c=document.getElementById('or-cp');
 if(!t)return;t.textContent=o[0];x.textContent=o[1];
 var msg='🕊️ '+o[0]+'\n\n'+o[1]+'\n\nOración de hoy · pazensupresencia.com/rezar-hoy';
 w.href='https://wa.me/?text='+encodeURIComponent(msg);
 c.addEventListener('click',function(){try{navigator.clipboard.writeText(msg).then(function(){c.textContent='¡Copiada!';});}catch(e){}});
})();'''

def bloque_oracion():
    return f'''<div class="oracion">
 <div class="halo">🕯️</div>
 <span class="eyebrow">La oración de hoy</span>
 <h2 id="or-tit">{ORACIONES[0][0]}</h2>
 <p class="texto" id="or-txt">{ORACIONES[0][1]}</p>
 <div class="botones"><a class="btn b-wa" id="or-wa" href="https://wa.me/" {EXT}>Enviar por WhatsApp</a><button class="btn b-lin-osc" id="or-cp" type="button">Copiar</button></div>
 <p class="micro" style="margin-top:16px">Cambia cada día. Compártela con quien la necesite.</p>
</div>
<script>{OR_JS}</script>'''

# ---------------- Música ----------------
VIDEOS = [("CsQpKkbjIaw", "Virgen de Guadalupe", "Ranchera"),
          ("8BWvtROh5YU", "Noche de Paz", "Villancico"),
          ("mX97jxPs9pc", "Villancicos flamencos", "Álbum completo")]
GENEROS = [("Rumba", "rumba cristiana", "g1"), ("Tango", "tango cristiano", "g2"), ("Jazz", "jazz cristiano", "g3"),
           ("Samba", "samba cristiana", "g4"), ("Reggae", "reggae cristiano", "g5"), ("Flamenco", "flamenco cristiano", "g6")]

MUSICA = f'''<section class="sec noche tech" id="musica"><div class="w">
 <div class="cab-sec"><div><span class="eyebrow">Nuestra música</span><h2>Suena en Spotify y YouTube</h2>
  <p class="lead">Canciones originales para alabar, rezar y descansar en Dios, en todos los estilos.</p></div>
  <div class="botones"><a class="btn b-oro" href="{SPOTIFY}" {EXT}>Seguir en Spotify</a><a class="btn b-linea" href="{YT_SUB}" {EXT}>Suscribirse en YouTube</a></div></div>
 <div class="descargas"><span class="eyebrow">Descárgalos · no están en Spotify</span>
  <div class="botones"><a class="btn b-oro" href="{VILLA_URL}" {EXT}>⬇ «La Virgen va de camino» (2,99 $)</a><a class="btn b-linea" href="{ALBUM_URL}" {EXT}>⬇ 12 villancicos flamencos · 4,99 $</a><a class="btn b-linea" href="{TONOS_URL}" {EXT}>🔔 Tonos para el móvil (2,99 $)</a></div></div>
 <div class="musica">
  <a class="reproductor" href="{SPOTIFY}" {EXT}>
   <div class="portada-rep"><img src="/img/logo-320.webp" alt="" width="320" height="320" loading="lazy"></div>
   <h3>Paz en Su Presencia</h3><div class="art">Música cristiana original · Spotify</div>
   <div class="barra"><i></i></div>
   <div class="controles"><span class="play"><svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span><span>Escuchar en Spotify</span></div>
  </a>
  <div>
   <div class="lista">{"".join(f'<a class="fila" href="https://www.youtube.com/watch?v={v}" {EXT}><span class="n">{i+1}</span><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180"><span class="nm">{t}<small>{g}</small></span><span class="ver">▶ Ver</span></a>' for i,(v,t,g) in enumerate(VIDEOS))}</div>
   <div class="generos">{"".join(f'<a class="gen {c}" href="{YT}/search?query={q.replace(" ","+")}" {EXT}><span><small>ESTILO</small>{n}</span></a>' for n,q,c in GENEROS)}</div>
  </div>
 </div>
</div></section>'''

CIRCULO = f'''<section class="sec cielo" id="circulo"><div class="w circulo">
 <div class="anillo"><img src="/img/jesus_circulo.webp" alt="" width="340" height="340" loading="lazy"></div>
 <div>
  <span class="eyebrow">Círculo de Paz</span>
  <h2>Ayúdanos a llevar oración a muchas casas</h2>
  <p class="lead">Paz en Su Presencia es un proyecto pequeño e independiente. Grabar cada canción y preparar cada vídeo tiene un coste. Si este canal te acompaña, puedes sostenerlo con una aportación voluntaria.</p>
  <div class="niveles">
   <a class="nivel" href="{STRIPE['3']}" {EXT}>US$ 3/mes<small>Amigo</small></a>
   <a class="nivel" href="{STRIPE['5']}" {EXT}>US$ 5/mes<small>Compañero</small></a>
   <a class="nivel" href="{STRIPE['10']}" {EXT}>US$ 10/mes<small>Sostén</small></a>
   <a class="nivel" href="{STRIPE['una']}" {EXT}>Una vez<small>Lo que quieras</small></a>
  </div>
  <p>🎁 Cada mes, los miembros del Círculo reciben por correo un imprimible de regalo.</p>
  <p class="garantia">Apoyo voluntario a un proyecto creativo: no es un donativo deducible ni está ligado a ninguna oración o intención; rezamos por todos por igual. Pago seguro con Stripe. Cambia o cancela cuando quieras en el <a href="{STRIPE['portal']}" {EXT}>portal de gestión</a>.</p>
 </div>
</div></section>'''

REDES_DESC = [("ig", "Instagram", "Fe cada día"), ("fb", "Facebook", "Comunidad"), ("tt", "TikTok", "Momentos de paz"),
              ("th", "Threads", "Conversamos"), ("pi", "Pinterest", "Ideas e imprimibles"), ("x", "X", "Al momento"), ("bs", "Bluesky", "Paz cada día"),
              ("yt", "YouTube", "Vídeos y oraciones"), ("sp", "Spotify", "Nuestra música")]
REDES_SEC = f'''<section class="sec noche"><div class="w">
 <div class="centro" style="margin-bottom:34px"><span class="eyebrow">Caminemos juntos</span><h2>Síguenos cada día</h2><p class="lead">Música, oración y paz en tus redes favoritas.</p></div>
 <div class="redes">{"".join(f'<a class="red r-{k}" href="{YT_SUB if k=="yt" else (SPOTIFY if k=="sp" else REDES[k][0])}" {EXT}>{red_svg(k)}<b>{n}</b><small>{d}</small></a>' for k,n,d in REDES_DESC)}</div>
</div></section>'''

CANCION_SEC = f'''<section class="sec cielo" id="cancion"><div class="w">
 <div class="pack regalo">
  <a href="{CANCION_URL}" {EXT}><img src="/img/cancion-navidad.webp" alt="Una canción con el nombre de tu familia" loading="lazy" width="600" height="600"></a>
  <div>
   <span class="ahorro">Canción personalizada</span>
   <h2 style="font-size:clamp(1.55rem,3.4vw,2.25rem)">¿Y si este año le regalas una canción con su nombre?</h2>
   <p>Una canción hecha para tu familia: cumpleaños, bodas, bautizos, aniversarios.</p>
   <p class="precio-cancion"><strong>desde US$ 27</strong></p>
   <div class="botones"><a class="btn b-oro" href="{CANCION_URL}" {EXT}>Quiero regalar una canción</a></div>
   <p class="nota-ia">Creada con ayuda de inteligencia artificial y revisada por nuestro equipo.</p>
  </div>
 </div>
</div></section>'''

AGUI_SEC = f'''<section class="sec cielo solo-aguinaldos" id="aguinaldos"><div class="w">
 <div class="pack destacado">
  <a href="{AGUI_URL}" {EXT}><img src="/img/aguinaldos.webp" alt="Novena de Aguinaldos 2026 para rezar en familia" width="600" height="600" loading="lazy"></a>
  <div>
   <span class="ahorro">Navidad 2026</span>
   <h2>🌟 Novena de Aguinaldos 2026</h2>
   <p class="sub-dest">Para rezar en familia del 16 al 24 de diciembre</p>
   <p>Las oraciones de cada día, los gozos y los villancicos para cantar juntos alrededor del pesebre. PDF ilustrado para descargar al momento e imprimir en casa.</p>
   <div class="botones"><a class="btn b-oro" href="{AGUI_URL}" {EXT}>Descargar la novena (3,99 $)</a><a class="btn b-linea b-discreto" href="/dia1">Descarga gratis el Día 1</a></div>
  </div>
 </div>
</div></section>'''

VILLA_SEC = f'''<section class="sec noche" id="villancico"><div class="w">
 <div class="pack destacado">
  <a href="{VILLA_URL}" {EXT}><img src="/img/villancico-virgen-camino.webp" alt="Portada del villancico La Virgen va de camino" loading="lazy" width="600" height="600"></a>
  <div>
   <span class="ahorro">Villancico flamenco</span>
   <h2>🎶 El villancico que se ha hecho viral: La Virgen va de camino</h2>
   <p>Escucha 30 segundos:</p>
   <audio class="muestra" controls preload="none" src="/audio/la-virgen-va-de-camino-muestra.mp3">Tu navegador no puede reproducir el audio.</audio>
   <div class="botones"><a class="btn b-oro" href="{VILLA_URL}" {EXT}>Descargar la canción (2,99 $)</a><a class="btn b-linea" href="{ALBUM_URL}" {EXT}>12 villancicos flamencos · 4,99 $</a><a class="btn b-linea" href="{TONOS_URL}" {EXT}>Póntela de tono en el móvil</a></div>
   <p class="nota-peq">No está en Spotify: solo aquí.</p>
  </div>
 </div>
</div></section>'''

ORG_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Paz en Su Presencia", "url": DOM, "logo": DOM + "/img/logo.png", "email": "hola@pazensupresencia.com", "sameAs": [REDES["ig"][0], REDES["fb"][0], REDES["tt"][0], REDES["th"][0], REDES["pi"][0], REDES["x"][0], REDES["bs"][0], YT, SPOTIFY]}, ensure_ascii=False) + "</script>"

ORDEN_TIENDA = ["aguinaldos", "nochebuena", "villancico", "album", "tonos", "lamguad", "lamnac", "packnav", "posadas", "reyes", "cancionero", "calendario", "packcol", "adviento", "cancion", "rosario", "navidad", "arca", "mandalas"]

# ---------------- PORTADA ----------------
INICIO = f'''{REGALO_SEC}

{AGUI_SEC}

{MUSICA}

{VILLA_SEC}

<section class="sec noche tech" id="tienda"><div class="w">
 <div class="cab-sec"><div><span class="eyebrow">Recursos para imprimir</span><h2>Vive la Navidad en casa</h2>
  <p class="lead">PDF ilustrados para descargar al momento e imprimir las veces que quieras.</p></div>
  <a class="btn b-linea" href="/tienda.html">Ver los {len(ORDEN_TIENDA)} recursos →</a></div>
 <div class="prods">{tarjeta("aguinaldos").replace('class="prod','class="solo-aguinaldos prod',1)}{tarjeta("reyes").replace('class="prod','class="tras-aguinaldos prod',1)}{"".join(tarjeta(k) for k in ["villancico","album","tonos","lamguad","lamnac"])}</div>
 {PACK}
 {CONFIANZA}
</div></section>

{CANCION_SEC}

<section class="sec cielo"><div class="w">{bloque_oracion()}</div></section>

{CIRCULO}

{REDES_SEC}

<section class="sec cielo" id="novena"><div class="w estrecho">
 <div class="centro" style="margin-bottom:26px"><span class="eyebrow">Regalo gratis</span><h2>Bendición de la casa · Día de Reyes 2027</h2>
  <p class="lead">{REGALO_LINEA}</p></div>
 {formulario("form-novena")}
</div></section>'''

pagina("index.html", "Paz en Su Presencia · Música cristiana, oración y recursos católicos",
       "Regalo gratis: Bendición de la casa para el Día de Reyes 2027, en PDF para imprimir. Además, música cristiana original, la oración de cada día y recursos católicos para rezar en familia.",
       INICIO, extra=ORG_LD, og="og-regalo.jpg")

# ---------------- REGALO (/regalo) ----------------
import os
os.makedirs("regalo", exist_ok=True)  # ahí viven también los PDF
pagina("regalo/index.html", "Regalo gratis: Bendición de la casa · Día de Reyes 2027",
       REGALO_LINEA, REGALO_SEC, ruta="/regalo", og="og-regalo.jpg")

# ---------------- TIENDA ----------------
grupos = [("Novedades de Navidad", ORDEN_TIENDA[:7]),
          ("Navidad en familia", ORDEN_TIENDA[7:14]),
          ("Más recursos", ORDEN_TIENDA[14:])]
AMAZON = f'''<div class="pack" style="margin-top:56px;background:linear-gradient(135deg,#1B2D57,#13234A);border-color:#ffffff26">
 <div style="font-size:4rem;text-align:center">📦</div>
 <div><span class="ahorro" style="background:#232F3E">También impreso</span>
  <h3 style="font-size:clamp(1.4rem,3vw,1.9rem)">«La Navidad de Jesús» en tapa blanda, en Amazon</h3>
  <p style="color:#C9D2E8">El libro para colorear, impreso y enviado a casa por Amazon. Ideal para regalar estas Navidades.</p>
  <div class="botones"><a class="btn b-oro" href="https://www.amazon.com/dp/B0HT1FD2N1" {EXT}>Amazon EE. UU.</a><a class="btn b-linea" href="https://www.amazon.es/dp/B0HT1FD2N1" {EXT}>Amazon España</a><a class="btn b-linea" href="https://www.amazon.co.uk/dp/B0HT1FD2N1" {EXT}>Amazon UK</a></div>
 </div>
</div>
<div class="otras-tiendas">
 <div class="otra"><span class="ico">📚</span><div><h3>Nuestros libros en Amazon</h3><p>Todos nuestros libros impresos, en nuestra página de autor.</p><a class="btn b-oro" href="{AMAZON_AUTOR}" {EXT}>Ver los libros en Amazon</a></div></div>
 <div class="otra"><span class="ico">🧡</span><div><h3>También en Etsy</h3><p>Nuestros imprimibles, también en nuestra tienda de Etsy.</p><a class="btn b-linea" href="{ETSY}" {EXT}>Ir a la tienda de Etsy</a></div></div>
</div>'''

TIENDA_HTML = f'''<section class="sec noche tech"><div class="w">
 <span class="eyebrow">Tienda</span>
 <h1 style="font-size:clamp(2.4rem,5.5vw,3.8rem)">Recursos católicos para rezar en familia</h1>
 <p class="lead">PDF ilustrados, música y láminas para descargar al momento. Precios en dólares estadounidenses (US$).</p>
 {"".join(f'<div class="grupo"><h3>{g}</h3><div class="prods">{"".join(tarjeta(k) for k in ks)}</div></div>' for g, ks in grupos)}
 {AMAZON}
 {CONFIANZA}
 <p class="centro" style="margin-top:30px;color:var(--secn);font-size:.92rem">Ilustraciones creadas con ayuda de inteligencia artificial y revisadas a mano. ¿Dudas? <a href="mailto:hola@pazensupresencia.com" style="color:var(--oro2)">hola@pazensupresencia.com</a> · <a href="{TIENDA}" {EXT} style="color:var(--oro2)">Tienda en Payhip</a></p>
</div></section>
{CIRCULO}'''
pagina("tienda.html", "Tienda · Recursos católicos imprimibles · Paz en Su Presencia",
       "Novena de Aguinaldos 2026, villancicos flamencos en MP3, tonos de Navidad, láminas de la Virgen de Guadalupe y del Nacimiento, Posadas, Kit de Reyes, calendario litúrgico 2027 y libros para colorear.", TIENDA_HTML)

# ---------------- REZAR HOY ----------------
REZAR = f'''<section class="sec cielo"><div class="w">{bloque_oracion()}</div></section>
<section class="sec noche"><div class="w estrecho">
 <div class="centro" style="margin-bottom:26px"><span class="eyebrow">Regalo gratis</span><h2>Bendición de la casa · Día de Reyes 2027</h2><p class="lead">{REGALO_LINEA}</p></div>
 {formulario("form-rezar")}
</div></section>'''
pagina("rezar-hoy.html", "La oración de hoy · Paz en Su Presencia",
       "Una oración católica breve para cada día, para rezar en casa y compartir por WhatsApp.", REZAR)

pagina("sobre-nosotros.html", "Quiénes somos · Paz en Su Presencia",
       "Paz en Su Presencia: música cristiana, oración y recursos católicos hechos en España para rezar en familia.", SOBRE + REDES_SEC)
pagina("aviso-legal.html", "Aviso legal · Paz en Su Presencia", "Aviso legal del sitio web Paz en Su Presencia.", AVISO)
pagina("privacidad.html", "Política de privacidad · Paz en Su Presencia", "Cómo trata Paz en Su Presencia tus datos personales.", PRIV)
pagina("cookies.html", "Política de cookies · Paz en Su Presencia", "Esta web no usa cookies de análisis ni de publicidad.", COOK)
pagina("uso-de-ia.html", "Uso de inteligencia artificial · Paz en Su Presencia", "Cómo y para qué usa Paz en Su Presencia la inteligencia artificial.", IA)
pagina("404.html", "Página no encontrada · Paz en Su Presencia", "Página no encontrada.",
       '<section class="pagina cielo"><div class="w estrecho centro"><script>/* /atajo/ -> /atajo (GitHub Pages no lo hace solo) */if(/.\\/$/.test(location.pathname))location.replace(location.pathname.replace(/\\/+$/,"")+location.search+location.hash)</script><h1>Esta página no existe</h1><p>Quizá te interese la oración de hoy o nuestro <a href="/regalo">regalo gratis</a>.</p><div class="botones" style="justify-content:center"><a class="btn b-osc" href="/">Ir al inicio</a><a class="btn b-lin-osc" href="/tienda.html">Ver la tienda</a></div></div></section>', ruta="/404.html")

paginas = ["", "regalo", "tienda.html", "rezar-hoy.html", "sobre-nosotros.html", "aviso-legal.html", "privacidad.html", "cookies.html", "uso-de-ia.html"]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOM}/{p}</loc><lastmod>2026-12-22</lastmod></url>\n" for p in paginas) + "</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /regalo-familia-g7k2/\n\nSitemap: {DOM}/sitemap.xml\n")
# ---------------- Redirecciones ----------------
# Valen para Netlify (_redirects) y para GitHub Pages (una carpeta con index.html por atajo).
REDIRS = [("novena", "/#novena", 302), ("colabora", "/#circulo", 302), ("circulo-de-paz", "/#circulo", 302), ("musica", "/#musica", 302),
          ("cancion", CANCION_URL, 301), ("aguinaldos", AGUI_URL, 301), ("villancico", VILLA_URL, 301), ("album", ALBUM_URL, 301),
          ("tonos", TONOS_URL, 301), ("laminas", "https://payhip.com/b/tCrS3", 301), ("nacimiento", "https://payhip.com/b/Mnsta", 301),
          ("amazon", AMAZON_AUTOR, 301), ("etsy", ETSY, 301), ("nochebuena", "https://payhip.com/b/2HrKD", 301), ("dia1", "https://payhip.com/b/THzFV", 301)]
# "!" = forzada: Netlify redirige aunque exista atajo.html, que es lo que sirve GitHub Pages en /atajo.
# /tienda no lleva carpeta: GitHub Pages ya sirve tienda.html en /tienda.
open("_redirects", "w").write("/tienda  /tienda.html  301\n" + "".join(f"/{a}  {d}  {c}!\n" for a, d, c in REDIRS))
import os
for a, d, _ in REDIRS:
    open(f"{a}.html", "w").write(f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Paz en Su Presencia</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={d}">
<link rel="canonical" href="{d if d.startswith("http") else DOM + d}">
<script>location.replace("{d}")</script>
</head><body><p><a href="{d}">Continuar →</a></p></body></html>
''')

# ---------------- Rutas relativas ----------------
# La web funciona igual en el dominio y en pazensupresencia.github.io/web/.
# 404.html queda con rutas absolutas: GitHub la sirve desde cualquier dirección.
import re, glob
def relativas(f, pre):
    h = open(f).read()
    def cambia(m):
        u = m.group(2)[1:]
        p, sep, resto = u.partition("#")
        if p and os.path.isdir(p): p += "/"
        return f'{m.group(1)}="{pre}{p}{sep}{resto}"'
    h = re.sub(r'\b(href|src)="(/(?!/)[^"]*)"', cambia, h)
    h = re.sub(r'url=/(?!/)', f'url={pre}', h)
    h = re.sub(r'location\.replace\("/(?!/)', f'location.replace("{pre}', h)
    open(f, "w").write(h)
for f in glob.glob("*.html"):
    if f != "404.html": relativas(f, "./")
relativas("regalo/index.html", "../")
print("OK")
