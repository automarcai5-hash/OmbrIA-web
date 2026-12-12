# Web OmbrIA (ombria.es)

Proyecto de trabajo de la web de OmbrIA. Aquí se trabaja todo lo relacionado con ombria.es: contenido, diseño, SEO, formularios y seguridad.

## La empresa
- **OmbrIA**: inteligencia artificial y automatización **para cualquier empresa, especializada en el sector medioambiental** (forestal, jardinería, viveros, agricultura…), desde el 2026-11-04. Antes, solo empresas forestales. Valencia capital (no Bocairent). Fundada en octubre de 2026.
- **Fundador: Marc.** Técnico Superior en Gestión Forestal y del Medio Natural (IES La Creueta, 2022–2024). Trabajo de campo: vivero en Camp de Mirra (2022), desbroces y plantación en Bretaña (2022), áreas cortafuegos con FORESMA (2023) y apeo y plantación en Islandia con la Icelandic Forestry Association (2024). Mensaje: "viene del monte"; quien hace el diagnóstico es quien lo implementa.
- Contacto: info@ombria.es · +34 644 34 24 30 · CP 46021 (debe coincidir en todo el schema).
- Redes: Instagram @marcchirlaque.ia, YouTube @marcchirlaque y LinkedIn (enlazadas en el pie y en `sameAs` del schema).

### Oferta
1. **Llamadas previas: gratuitas** y sin compromiso.
2. **Diagnóstico Inicial IA & Cyber: de pago.** Pasos: auditoría y dibujo de procesos (marketing, ventas, entrega del servicio y administración; de cara al cliente nunca «delivery» ni «BPMN», desde el 2026-11-23) → mejoras y oportunidades (stack, automatización, IA solo si tiene sentido) → revisión de ciberseguridad (accesos, datos, dependencias, riesgos) → roadmap priorizado por impacto y riesgo.
3. **Implementación**: ejecución del roadmap, orquestación de herramientas, agentes y flujos de IA, formación y seguimiento.

Tono: "sin humo", no vender IA por vender. Mantener este mensaje coherente en todas las páginas.

## Infraestructura
- Hosting: **Vercel** (plan gratuito). Código en GitHub `automarcai5-hash/OmbrIA-web`, rama `main`. **Cada push a `main` se publica automáticamente**: pedir confirmación antes de hacer push.
  - El despliegue automático a veces tarda **hasta unos 10–15 minutos** en arrancar (el 2026-10-21 tardó unos 10 min, aunque la conexión con GitHub estaba bien). Esperar antes de darlo por fallido. Ver despliegues con `vercel ls ombria-web` (el CLI de Vercel tiene sesión iniciada como `automarcai5-6363`, proyecto `marc-s-projects5/ombria-web`). Solo si no llega, publicar a mano con `vercel deploy --prod --yes` desde esta carpeta y con el árbol de git limpio.
- Dominio `ombria.es` en **IONOS** (renovación automática, próxima: 15/05/2027). Los DNS apuntan a Vercel (`ombria.es` → 216.198.79.1; `www` → CNAME `vercel-dns-017.com`). `www` redirige a `ombria.es` (308).
- Correo info@ombria.es: IONOS Correo Basic, redirigido a automarcai5@gmail.com.
- Coste aproximado: 46 €/año (10 € el dominio y 36 € el correo).
- Google Analytics 4 `G-SFWQ53K1MT`: lo carga `cookies.js` solo después de que el visitante acepte las cookies. Google Search Console verificado (`google5a9344feb8c55a99.html` y meta en index).
- Más documentación (fuera del repo): `Empresa OmbrIA/Administracion/Info Página Web OmbrIA i Contrasenyes/`. En parte está desactualizada: la landing ya no es `diagnostico-automatizacion-ia.html` ni usa el webhook `diagnostico-leads`.

## Estructura del código
Web estática: HTML + CSS + JS sin framework ni build.
- Páginas: `index.html`, `servicios.html`, `nosotros.html`, `contacto.html`, `blog.html`, `diagnostico.html` (landing de captación, sin menú; servida en `/diagnostico` por el rewrite de `vercel.json`) y legales (`aviso-legal`, `privacidad`, `cookies`).
- `assets/css/ombria-2026.css` (desde el 2026-11-04): diseño de las páginas principales, las legales, el blog y sus artículos. **Desde el 2026-12-07, azul eléctrico** (Marc: «azul eléctrico con blanco y negro, con destellos flotando como estrellas, parecido a los regalos»): negro `--bg #05070D`, blanco `--ink #F4F7FF`, azul `--brand #2E9BFF` / `--brand-2 #7CC3FF` / `--accent #4DAEFF`, fuente Outfit. Usar las variables, no colores sueltos. Marc lo quiere **claro, al grano y con poco texto**.
  - El fondo animado va **solo en el CSS**, sin tocar el HTML, para que lo hereden todas las páginas y los artículos del bot: `body::before` (halos y rejilla que se mueve) y `body::after` (estrellas y destellos que parpadean: `assets/img/estrellas.svg` y `estrellas-2.svg`, con animación SMIL). Botones con destello y pulso, `h1 em` con degradado que brilla, `.pill` con punto que late y borde de luz que gira en `.cta-box` y `.article-cta`.
  - Iconos de línea en SVG (nunca emojis) en las tarjetas (`.ico`) y en contacto.
  - `diagnostico.html` **no usa este CSS** (tiene su propio `<style>`): el diseño azul está copiado al final de su bloque de estilos. Si se cambia el diseño, cambiarlo también allí.
  - Copias del diseño verde anterior en `historial/2026-12-07-diseno-azul/`.
  - **`/assets` se guarda 30 días en el navegador**: las páginas enlazan `ombria-2026.css?v=20261207`. Al cambiar el CSS, subir la versión (`?v=AAAAMMDD`) en todas las páginas **y** en el nodo «Preparar GitHub» del bot; si no, quien ya visitó la web sigue viendo el diseño viejo.
  - Cabecera (`header.top`) y pie iguales en todas las páginas. En la portada, una ilustración SVG propia (no la foto de Marc). Su foto va en Nosotros.
  - `assets/css/ombria-tech.css` (el antiguo "HUD forestal") solo lo usan ya las landings de recursos (`plantilla-apps`, `prompts-campo`, `crm-claude-code`, `buscador-clientes`, `cuestionario-clientes`) y los dos `blog-*.html` huérfanos.
  - Los enlaces internos a `/diagnostico` van **sin UTM** (pisarían la fuente real del visitante). Excepción: el recuadro final de cada artículo lleva `utm_source=blog&utm_medium=organico&utm_content=<slug>`.
- `cookies.js`: banner de consentimiento y carga de GA4. Va en todas las páginas.
- `assets/utm.js`: guarda las UTMs de entrada en `localStorage` y rellena los campos ocultos `utm_*`, `pagina_entrada` y `referrer` de cualquier formulario. Incluirlo en toda página nueva.
- `blog/`: artículos. Los dos `blog-*.html` de la raíz son antiguos y están huérfanos.
- `assets/antispam.js`: campo trampa y tiempo mínimo en los formularios (ver "Formularios").
- `vercel.json`: cabeceras de seguridad (incluida la CSP), caché de `/assets` y rewrites.
- `.vercelignore`: evita que se publiquen `CLAUDE.md`, `.claude/` y `historial/`.
- `historial/`: lo hecho en cada sesión grande, con sus scripts. El rediseño del 2026-11-04 (qué pidió Marc, decisiones, cambios del bot y herramientas) está en `historial/2026-11-04-rediseno-web/README.md`.

### Crear o cambiar una página (diseño 2026)
- Usar `historial/2026-11-04-rediseno-web/herramientas/montar.py`: pone el `<head>` común (fuentes, `ombria-2026.css`, `cookies.js`), la cabecera, el pie, el menú y `utm.js`. Los formularios tienen que añadir `antispam.js` en su cuerpo (como `contacto-cuerpo.html`).
- Piezas reutilizables del CSS: `page-hero` + `pill` + `h1 em` (palabra en turquesa), `card`, `grid g2/g3`, `head center` + `label`, `dark`, `white`, `faq` (`<details>`), `cta` + `cta-box`, `btn` / `btn ghost` / `btn light`.
- Textos cortos y al grano. Mensaje: IA para cualquier empresa, especializada en el sector medioambiental. Sin cifras inventadas.
- Si se cambia la cabecera o el pie, regenerar `plantilla.js` (`hacer_plantilla.py`) y actualizar el nodo «Preparar GitHub» del bot del blog; si no, los artículos nuevos saldrán con la cabecera antigua.

## Blog: lo publica un bot
El flujo de n8n **Agente creador de blog OmbrIA** (`58WdGeVhd2HAnF2y`) hace commits como "OmbrIA Bot": crea `blog/<slug>.html`, añade la tarjeta en `blog.html` y la URL en `sitemap.xml`.
- Hacer `git pull` antes de trabajar.
- Si cambia la estructura de `blog.html` o la plantilla de los artículos, el flujo puede dejar de encajar: avisar a Marc antes.
- **Desde el 2026-11-04** el bot usa la plantilla nueva (nodo «Preparar GitHub»: función `construirArticulo`, categoría «IA medioambiental») y la tarjeta del nodo «Preparar Blog Index» lleva la etiqueta «IA medioambiental». Copia del flujo anterior en `../copias-flujos/blog-bot-58WdGeVhd2HAnF2y-2026-11-04-antes-rediseno.json`.
  - `blog.html` tiene que conservar **una sola** marca `<div class="blog-grid">`: el bot inserta las tarjetas justo detrás.
  - Pestañas del blog: «IA medioambiental» e «IA para empresas». La categoría sale del texto de `.blog-tag` (si contiene «empresas», va a IA para empresas).
  - **Dos líneas automáticas que se alternan en cada publicación** (Marc lo quiere todo en automático, sin tocar nada): `Math.floor($now.ordinal / 2) % 2 === 1` → «IA para empresas» (pymes de cualquier sector); si no, «IA medioambiental». Lo usan 6 nodos: «Get Google Trends» (semillas de cada línea), «Elegir el mejor tema SEO» (reglas y keywords de reserva de cada línea), «Borrador inicial» (lectores), «Seleccionar Foto Portada», «Preparar GitHub» y «Preparar Blog Index» (etiqueta).
  - **Portadas de la línea de empresas:** ilustraciones propias en `assets/blog-fotos-empresas/`: **30 portadas** `portada-XX-<tema>.jpg` (desde el 2026-12-07), cada una con una escena distinta, en azul eléctrico, negro y blanco con destellos. Las antiguas `empresa-XX` se borraron: eran la misma oficina con otro icono y Marc veía «siempre la misma foto». El nodo «Seleccionar Foto Portada» tiene el catálogo `PORTADAS_EMPRESAS` (archivo → palabras clave) y elige la portada libre que más encaja con el tema y el título; si ninguna encaja, una libre al azar. Las usadas salen del campo «Imagen portada» de Airtable. Script: `historial/2026-12-07-portadas-empresas/portadas_empresas_v2.py` (se captura con Edge headless). **Para añadir portadas:** escena nueva en el script, JPG en la carpeta y entrada en `PORTADAS_EMPRESAS`. Ojo: `/assets` se cachea 30 días, así que una imagen cambiada se publica con **nombre nuevo**, no sobrescribiendo. Marc no quiere fotos de campo ni de monte en esos artículos. La línea medioambiental sigue con las fotos de `assets/blog-fotos/`. 
- **Temas (desde el 2026-10-26): sector medioambiental y verde.** Jardinería, parques y zonas verdes, desbroces y trabajos forestales, viveros, agricultura, riego, poda e incendios, con un ángulo práctico de gestión, digitalización, automatización o IA. Así lo decidió Marc. Funciona así:
  - «Get Google Trends» consulta el último mes sobre una semilla que rota (desde el 2026-11-04, con el índice `Math.floor($now.ordinal / 4)` dentro de cada línea). Línea medioambiental: jardinería, agricultura, incendios forestales, viveros, desbroce, poda de árboles, riego, parques y jardines, gestión forestal y plagas en cultivos. La de empresas tiene su propia lista (ver el historial del 2026-11-04).
  - «Elegir el mejor tema SEO» descarta la IA o tecnología genérica, los famosos y la economía, y evita los drones. Si nada sirve, usa una keyword de reserva que también rota (14 temas).
  - El script con estos cambios está en el historial del 2026-10-26. Para cambiar las semillas o la reserva, editar las listas de esas expresiones en n8n.
- Se ejecuta cada 2 días a las 8:00. Para ver si falla, revisar las ejecuciones por la API (`/executions?workflowId=58WdGeVhd2HAnF2y`).
- Publica en GitHub con la credencial de n8n **«GITHUB blog OmbrIA»** (id `FwXEb3r8iJYChIJx`, cabecera `Authorization: Bearer <token>`). El token es el de grano fino **«Web Ombria»** de GitHub: solo da acceso a `OmbrIA-web`, con Contents de lectura y escritura, y desde el 2026-10-26 no caduca. El 2026-10-22 caducó y el blog estuvo parado hasta el 26.
  - Si da 401 «Bad credentials», el token ha caducado o se ha revocado. Si da 403 «Resource not accessible by personal access token», le falta el repositorio o el permiso de Contents (se arregla editando el token en GitHub, sin cambiarlo).
  - La API de n8n no permite editar credenciales (PATCH da 405). Para cambiar el token: crear una credencial nueva con POST, apuntar a ella los 7 nodos de GitHub del flujo y borrar la antigua.
  - Para lanzar el blog fuera de su horario, se añade un momento un nodo Webhook conectado como el Schedule Trigger, se llama al webhook y se devuelve el flujo a como estaba.
- Modelos de OpenAI: el 2026-10-26 se cambió `gpt-4` (retirado por OpenAI) por `gpt-4.1` en «Elegir el mejor tema SEO» y «Borrador inicial». Si un nodo da 404 «model … deprecated», cambiar el modelo.

## Formularios → ERP
`contacto.html` y `diagnostico.html` envían por `fetch` al webhook `https://ombria-n8n.fhqb2h.easypanel.host/webhook/captacion-leads` (flujo **ERP OmbrIA · 1 · Captación de leads con UTMs** `SkjjNtCU9B1FJcWl`, base del ERP `appM5QdRYE0ATXNic`).
- Cada formulario lleva un campo oculto `formulario` (`contacto` / `diagnostico`) que el ERP usa como fuente. Un formulario nuevo necesita su propio valor.
- Si falla el envío, se muestra un aviso con el email y el teléfono.
- **Lead magnets de la marca personal (2026-10-18):** `plantilla-apps.html` (servida en `/plantilla-apps`, `noindex`, fuera del sitemap) envía a otro webhook, `…/webhook/lead-magnet` (flujo **Marca personal · Lead magnet → ERP** `itHEc4poAv71nK6q`), con `formulario=plantilla-apps` y un campo `recurso`. El lead entra en el mismo CRM del ERP, pero recibe un email con la plantilla en vez del de «te contactamos en 24 h». Tras el formulario (o con `?acceso=1`, el enlace del email) se muestran los 3 prompts. Llega desde el DM de ManyChat del reel de Claude Artifacts con `?utm_source=instagram&utm_medium=reel&utm_campaign=reel-apps&utm_content=reel-apps`.
- **`prompts-campo.html` (2026-10-22, servida en `/prompts-campo`, `noindex`):** 3 prompts para técnicos de campo (parte diario, informe de inspección y presupuesto) del reel «Informe en 1 minuto». Misma estructura que `plantilla-apps.html`, con `formulario=prompts-campo`. Desde ese día, el flujo del lead magnet elige el email según `formulario` (catálogo `RECURSOS` en el nodo «Procesar y Normalizar Datos»). **Un recurso nuevo = página nueva + entrada nueva en ese catálogo.**
- **Recursos de YouTube (2026-10-22, `noindex`, misma estructura):** `crm-claude-code.html` (`/crm-claude-code`, 4 prompts para montar un CRM con Claude Code, vídeo YT-2) y `buscador-clientes.html` (`/buscador-clientes`, plantilla de n8n del buscador de clientes en Google Maps, vídeo YT-3). La plantilla está en `assets/descargas/buscador-clientes-google-maps-n8n.json`: es el flujo `28ioIN8Yd7s2hXll` **limpio** (sin la dirección de Marc ni IDs de Airtable o credenciales). Si se regenera, volver a limpiarla.
- **`rea-claude-code.html` (2026-11-10, `/rea-claude-code`, `noindex`, misma estructura):** guía para recrear herramientas con Claude Code y REA (qué sí y qué no, instalación y 4 prompts), vídeo YT-7. Entrada `rea-claude-code` en el catálogo `RECURSOS` del flujo del lead magnet (copia previa del flujo en `../copias-flujos/lead-magnet-itHEc4poAv71nK6q-2026-11-10-antes-rea.json`).
- **`skills-claude.html` y `plugin-google.html` (2026-11-25, `/skills-claude` y `/plugin-google`, `noindex`, misma estructura que `ia-local`):** regalos de los vídeos YT-10 (pack de 5 skills en `assets/descargas/skills-claude-ombria.zip`, sin datos de Marc) y YT-11 (guía del plugin Elephant-Goldfish de Google). Entradas `skills-claude` y `plugin-google` en el catálogo `RECURSOS` del flujo del lead magnet (copia previa en `../copias-flujos/lead-magnet-itHEc4poAv71nK6q-2026-11-25-antes-skills-plugin.json`).
- **REQUISITO de todos los regalos con prompts: «Copiar todo» (Marc, 2026-12-05: «así para siempre con todos, fácil y sencillo»; reforzado el 2026-12-06: «que no vuelva a pasar»).** Sin excepciones; comprobarlo antes de enseñar o publicar una página. Modelos: `crm-gratis.html` (pasos en orden) y `nod-n8n.html` (recados sueltos: la herramienta enseña la lista y pregunta cuál hacer).
  - Tres pasos cortos («Hazlo en 1 minuto») y **un botón grande que copia todo de golpe** (`.copiar-todo`, texto en un `<pre id="todo" hidden>`). La persona lo pega en Claude y le dice «sigue». No tiene que leer nada.
  - El texto copiado empieza por «Hola, Claude. Quiero que me hagas…», con las reglas: de uno en uno, esperar a «sigue» y sin tecnicismos. Si hace falta un dato del usuario (nombre del negocio, color…), Claude lo pregunta.
  - Debajo, en pequeño, el mismo texto en `.txt` para descargar y arrastrar a Claude (`assets/regalos/<recurso>-prompts.txt`). En `.txt`, no en `.md` ni en `.html`: se abre en cualquier ordenador.
  - Los prompts uno a uno, plegados en `<details class="todos">` («Ver los prompts uno a uno»).
- **Antispam (2026-10-21):** `assets/antispam.js` añade a cada formulario un campo trampa invisible (`sitio_web_hp`) y exige 2,5 s desde la carga. Cada formulario llama a `ombriaEsBot(form, data)` antes del `fetch`: si es un bot, muestra el éxito sin enviar nada, y el campo trampa se quita de los datos. Un formulario nuevo debe incluir el script y hacer esa llamada. Solo frena a los bots que rellenan el formulario; los que llaman al webhook directamente tendrían que filtrarse en n8n (no está hecho).

## Seguridad (revisada el 2026-10-21)
- HTTPS con TLS 1.3 y certificado de Let's Encrypt renovado por Vercel. `http` → `https` con 308.
- Las cabeceras de `vercel.json` son HSTS (`includeSubDomains`, sin `preload`), `X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Permissions-Policy` y **Content-Security-Policy**.
- La CSP solo permite estos orígenes externos: scripts de `www.googletagmanager.com`, CSS de Google Fonts, `fetch` a `ombria-n8n.fhqb2h.easypanel.host` y Google Analytics, e imágenes de cualquier `https:`. Admite scripts inline (`'unsafe-inline'`). **Si se añade un servicio externo nuevo (un vídeo de YouTube, un mapa, Calendly, otro script…), hay que añadir su dominio a la CSP**, porque si no el navegador lo bloquea. Se prueba con un servidor local que imite las cabeceras y Chrome headless, mirando si la consola muestra "violates the following Content Security Policy".
- La web es estática (sin WordPress, sin base de datos y sin panel), así que tiene muy poca superficie de ataque.

- **Regalos de los reels 46–52 (2026-12-09, `noindex`, modelo profesional):** `agency-agents` (EQUIPO), `plugins-claude-code` (PLUGINS), `ecc-claude-code` (ECC) y `google-gratis` (GOOGLE), generadas con `../regalos_46_52.py` a partir de `claude-code-7-usos.html`. Las imágenes son fotogramas de los reels y una miniatura real hecha con Gemini. Tienen su rewrite en `vercel.json` y su entrada en `RECURSOS` (copia previa en `../copias-flujos/lead-magnet-itHEc4poAv71nK6q-2026-12-09-antes-regalos-46-52.json`). DM de Blotato: EQUIPO 50683, PLUGINS 50684, ANIMA 50685 (a `claude-code-edita`) y ECC 50686. A GOOGLE (33548) se le cambió el botón a `google-gratis`; copia anterior en `editor-reels-ia/marca/automatizaciones/google-33548-antes-2026-12-09.json`.
- **Regalos de YT-17, YT-19 y YT-20 (2026-12-11, `noindex`, NOCHE AZUL con «Copiar todo»):** `fabrica-skills` (Gemini Notebook: fuentes, prompt maestro y la skill del panel), `facturas-gratis` (6 prompts del programa de facturas con Claude Code) y `chatgpt-dots` (10 encargos para el dot). Generadas con `../regalos_yt17_19_20.py` a partir de `segundo-cerebro.html`; imágenes = fotogramas de los vídeos. Rewrites en `vercel.json` y entradas en `RECURSOS` (copia previa en `../copias-flujos/lead-magnet-2026-12-11-antes-regalos-yt17-19-20.json`). **Falta incrustar el vídeo** (comentario `<!-- VÍDEO -->`) cuando se publique cada uno.

## Estadísticas y conversiones (2026-12-07)
- **Analytics no se puede leer desde aquí**: Google bloquea el login de `gcloud` con permisos de Analytics y Search Console. Marc pasa capturas, o habría que crear un cliente OAuth propio en el proyecto `ombria`.
- Foto del 2026-12-07: 12 usuarios y 35 vistas en 7 días (solo cuenta a quien acepta cookies). En Search Console, 113 clics y 1.740 impresiones en 3 meses, posición media 11; 65 clics son de la marca «ombria».
- **Evento de conversión `generate_lead`:** lo manda `cookies.js` (al final) cuando un `fetch` POST a `/webhook/captacion-leads` o `/webhook/lead-magnet` responde bien, con `formulario`, `tipo_lead` (contacto o regalo) y `fuente`. Vale para todas las páginas que cargan `cookies.js`, sin tocar cada formulario. Marc tiene que marcarlo como **evento clave** en Analytics.
- La portada enlaza 3 guías del blog («Guías gratis») para empujarlas en Google: IA para pymes, automatización de tareas y apps de IA gratis.

## SEO
- Cada página lleva title, description, `canonical`, Open Graph, Twitter Card y JSON-LD. Al crear o cambiar una página, mantenerlos y actualizar `sitemap.xml`.
- Objetivo: title de 50 a 60 caracteres y description de 150 a 155. Palabra clave principal: "IA / automatización para empresas", con el nicho medioambiental (forestal, jardinería, viveros) como especialidad.

### Kit de auditoría SEO
La skill **`auditoria-seo`** está en [.claude/skills/auditoria-seo/SKILL.md](.claude/skills/auditoria-seo/SKILL.md). Se activa con "audita el SEO" y es una copia del kit original de `Empresa OmbrIA/Skills-HERRAMIENTAS/kit-auditoria-seo/`.
- Analiza 8 categorías con estos pesos: meta 20 %, headings 15 %, imágenes 10 %, enlaces 10 %, OG/social 10 %, schema 10 %, técnico 15 % y contenido 10 %. Genera un dashboard HTML con la nota de 0 a 100 y las 5 correcciones principales.
- Regla: solo datos reales medidos en la web publicada.
- Los informes se guardan en la carpeta del kit (no en este repo, porque se publicarían). El último es `auditoria-seo-ombria-es.html`, del 10/10/2026.

### Estado de la auditoría del 10/10/2026 (revisado el 15/10/2026)
- ✅ Páginas legales, banner de cookies con GA4 tras el consentimiento y enlaces sociales.
- ✅ Código postal unificado (46021).
- ✅ Enlaces `target="<em>blank"` del blog corregidos.
- ⏳ **Imágenes pesadas**: `assets/` ocupa 24 MB y hay JPG de unos 1 MB (`ombria-13/14/16/17/1.jpg`). Falta pasarlas a WebP (máx. 1600 px, unos 150 KB), reducir el hero, usar `<img loading="lazy">` en la galería y aligerar el logo.
- ✅ **Canibalización por "drones forestales España" (resuelta el 2026-12-07)**: `drones-forestales-espana-incendios`, `-tecnologia` y `-aplicaciones-tendencias` se juntaron en `revolucion-drones-forestales-espana.html` (el que más clics tenía) y redirigen a él con 301 en `vercel.json`. Copias en `historial/2026-12-07-seo/`. Antes:: hay 5 artículos (tecnologia, aplicaciones-tendencias, revolucion, incendios…) y no hay redirecciones 301 en `vercel.json`. Los temas ajenos al sector (Chip Roy, Michael Burry, riesgo existencial, Anthropic) diluyen la autoridad temática.
- ⏳ **Artículos huérfanos**: `blog-agente-ia-empresa-forestal.html` y `blog-automatizacion-procesos-forestales.html` no están en el blog ni en el sitemap.
- ⏳ Titles: home 35 caracteres (corto), contacto 70 y diagnóstico 68 (largos), artículos de 67 a 84.
- ✅ Errata "ombreia" corregida (2026-12-07). Ese artículo se reescribió como guía general de apps de IA gratis (248 impresiones y 2,4 % de clics en Search Console), con la etiqueta «IA para empresas».
- ⏳ `/favicon.ico` devuelve 404.

## Forma de trabajar
- **El trabajo de la web se hace desde este proyecto** (Marc, 2026-11-04: el rediseño se hizo por error desde «Marca personal»).
- Todo en español, también los commits (cortos, estilo "Sección: qué cambia").
- Para probar en local: `python -m http.server` en esta carpeta. Las rutas con `/` inicial (`/cookies.js`, `/diagnostico`) no funcionan abriendo el archivo directamente.
- Nunca poner claves (n8n, Airtable…) en el código de la web: todo lo que hay aquí es público.
- **Regalos de los reels 39–45 (2026-11-30, `noindex`, misma estructura que `ia-local`):** `web-claude` (WEB), `instagram-claude` (DATOS), `miniaturas-claude` (MINIATURA), `borradores-gmail` (BORRADOR), `claude-reflect` (WRAPPED) y `prompts-trabajo` (TRABAJO), con su rewrite en `vercel.json` y su entrada en el catálogo `RECURSOS` del flujo del lead magnet (copia previa en `../copias-flujos/lead-magnet-itHEc4poAv71nK6q-2026-11-30-antes-regalos-reels.json`). Generadas con un script a partir de `ia-local.html`.
- **Diseño de TODAS las páginas de regalo (Marc, 2026-12-01): estilo NOCHE AZUL animado**, el de `skills-claude.html` (azul eléctrico #2E9BFF, rejilla que se mueve, halos, chispas, borde de luz que gira, botón con destello y bloques que aparecen). Las 17 lo llevan. **Una página de regalo nueva se hace copiando `skills-claude.html`**, nunca las verdes antiguas. **Desde el 2026-12-01 (Marc: «de ahora en adelante los regalos los quiero así») cada página lleva el modelo profesional:** barra con el logo (`assets/logo.png` en cuadrito blanco) y el botón de @marcchirlaque.ia; tarjeta de autor con su foto (`assets/marc-perfil.jpg`); iconos SVG de línea (nunca emojis) en «qué incluye»; **una imagen real del resultado** en `assets/regalos/<slug>.jpg` (la animación del reel recortada de la tarjeta, la miniatura del vídeo de YouTube o una captura real; nunca inventada); el cierre con su foto y el botón naranja «Reservar la llamada» a /diagnostico con UTM; y el pie con Instagram, YouTube y los enlaces legales. Script de referencia: `regalos_pro.py` (se aplicó a las 17). Todas llevan también la casilla opcional `novedades` (emails de bienvenida, flujo `VR2WJT1mhVaCh8XK`).

## Sello de Grabovoi (desde el 2026-12-04)
- Marc pidió poner el «combo de proyectos» de Grabovoi (`11981 · 419 588 71 · 71427321 893 · 91688 · 519 7148`) en todas las páginas, diminuto y en plateado arriba a la derecha.
- Lo pone el bloque final de `cookies.js` (lo cargan todas las páginas y los artículos del blog), así que no hay que tocar la plantilla ni el bot del blog. Una página nueva lo lleva si carga `cookies.js`.
- `cuestionario-clientes.html` no carga `cookies.js` y no lo lleva.
