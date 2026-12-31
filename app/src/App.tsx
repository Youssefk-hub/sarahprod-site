import { createPortal, flushSync } from 'react-dom'
import React, { useEffect, useMemo, useRef, useState, type CSSProperties } from 'react'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { SplitText } from 'gsap/SplitText'
import { useGSAP } from '@gsap/react'
import DATA from './data.json'
import EXTRA from './extra.json'
import ARTICLES from '../../donnees/articles.json'
const FAQ = EXTRA.faq as unknown as Record<string, [string, string][]>
const PHOTOS = EXTRA.photos as unknown as Record<string, [string, string][]>
gsap.registerPlugin(useGSAP, ScrollTrigger, SplitText)

type D = { iso: string; ville: string; salle: string; h: string; pays: string; lien: string; exact: boolean ; px?: Px; bientot?: string }
type Show = { id: string; titre: string; genre: string; dates: D[]; texte: string[]; fiche: [string, string][] }
type Page = { p: 'accueil' } | { p: 'spectacle'; id: string; ville?: string } | { p: 'programme'; q?: string } | { p: 'actus' } | { p: 'pros' } | { p: 'apropos' } | { p: 'contact'; sujet?: string } | { p: 'mentions' } | { p: 'confidentialite' } | { p: 'alertes' } | { p: 'article'; slug: string }

/* adresses réelles du site : chaque page a son URL, comme sur l'ancien sarahprod.com (les liens des pubs et de Google restent bons) */
const CHEMIN: Record<string, string> = { accueil: '/', programme: '/dates', actus: '/actualites', pros: '/programmateurs', apropos: '/qui-sommes-nous', contact: '/contact', mentions: '/mentions-legales', confidentialite: '/confidentialite', alertes: '/alertes' }
const chemin = (p: Page): string => {
  if (p.p === 'spectacle') return `/spectacle/${p.id}${p.ville ? `?ville=${encodeURIComponent(slugV(p.ville))}` : ''}`
  if (p.p === 'article') return `/actualites/${p.slug}`
  if (p.p === 'programme' && p.q) return `/dates?q=${encodeURIComponent(p.q)}`
  if (p.p === 'contact' && p.sujet) return `/contact?sujet=${encodeURIComponent(p.sujet)}`
  return CHEMIN[p.p]
}
const lire = (): Page => {
  const w = window as Window & { __ROUTE__?: string }
  const u = new URL(w.__ROUTE__ || location.href, location.origin)
  const q = u.searchParams, chem = u.pathname.replace(/\.html$/, '').replace(/\/+$/, '') || '/'
  const ancien = q.get('spectacle') // anciens liens ?spectacle=…
  if (ancien && SHOWS.some((x) => x.id === ancien)) return { p: 'spectacle', id: ancien, ville: q.get('ville') || undefined }
  const m = chem.match(/^\/spectacle\/([^/]+)$/)
  if (m && SHOWS.some((x) => x.id === m[1])) return { p: 'spectacle', id: m[1], ville: q.get('ville') || undefined }
  const a = chem.match(/^\/actualites\/([^/]+)$/)
  if (a && ARTICLES.some((x) => x.slug === a[1])) return { p: 'article', slug: a[1] }
  if (chem === '/dates') return { p: 'programme', q: q.get('q') || undefined }
  const k = Object.keys(CHEMIN).find((x) => CHEMIN[x] === chem)
  if (k === 'contact') return { p: 'contact', sujet: q.get('sujet') || undefined }
  if (k && k !== 'accueil') return { p: k } as Page
  // anciennes ancres de l'accueil
  if (u.hash === '#dates' || u.hash === '#spectacles') return u.hash === '#dates' ? { p: 'programme' } : { p: 'accueil' }
  if (u.hash === '#alertes') return { p: 'alertes' }
  if (u.hash === '#historique') return { p: 'apropos' }
  return { p: 'accueil' }
}
let GO: (p: Page) => void = () => {}
/* vrai lien <a href> (Google et les IA suivent les liens), navigation sans rechargement au clic */
function A({ to, children, onClick, ...r }: { to: Page; children: React.ReactNode } & Omit<React.AnchorHTMLAttributes<HTMLAnchorElement>, 'href'>) {
  return <a href={chemin(to)} onClick={(e) => { onClick?.(e); if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return; e.preventDefault(); GO(to) }} {...r}>{children}</a>
}

const AUJ = new Date().toISOString().slice(0, 10)
const SHOWS = (DATA as unknown as Show[]).map((x) => ({ ...x, dates: x.dates.filter((d) => d.iso >= AUJ) }))
/* chaque spectacle garde la couleur de son affiche : un fond sombre et une couleur vive */
const TEINTE: Record<string, [string, string]> = {
  flashdance: ['6 22 48', '255 79 168'], 'dirty-dancing': ['41 0 47', '255 64 160'], 'jungle-book': ['37 50 24', '214 224 74'],
  grease: ['6 64 66', '242 84 98'], sardou: ['40 28 18', '217 178 122'], 'mamma-mia': ['22 10 42', '240 160 97'],
  gitans: ['59 20 24', '230 90 70'], pinocchio: ['78 22 16', '232 110 80'], aladin: ['30 36 74', '84 199 215'],
  cendrillon: ['10 19 77', '120 170 255'], 'petite-sirene': ['22 40 46', '81 186 165'],
}
const scene = (id: string) => { const [f, a] = TEINTE[id] || ['20 20 20', '237 237 233']; return { ['--bg' as string]: f, ['--ink' as string]: '240 238 232', ['--acc' as string]: a } as CSSProperties }
const NOM: Record<string, string> = { flashdance: 'Flashdance', 'jungle-book': 'Le Livre de la Jungle', 'dirty-dancing': 'Dirty Dancing', grease: 'Grease', sardou: 'Générations Connemara', 'mamma-mia': 'Mama Mia !', gitans: 'Gitan(s)', cendrillon: 'Cendrillon', aladin: 'Aladin', 'petite-sirene': 'La Petite Sirène', pinocchio: 'Pinocchio' }
const PHOTO: Record<string, string> = { flashdance: '/n/img/flashdance-photo-01.jpg', 'jungle-book': '/n/img/ldj-scene-troupe.jpg' }
const aff = (id: string) => `/n/img/affiches-${id}.jpg`
const visuel = (id: string) => PHOTO[id] || aff(id)
const sans = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim()
/* ?ville= des pubs : « evry », « Évry », « sanary » ou « sanary-sur-mer » trouvent la même date */
const slugV = (s: string) => sans(s).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
const memeVille = (v: string, q: string) => { const a = slugV(v), b = slugV(q); return !!b && (a === b || a.startsWith(b + '-')) }
const fmt = (iso: string, o: Intl.DateTimeFormatOptions) => new Date(iso + 'T12:00:00').toLocaleDateString('fr-FR', o)
const longue = (iso: string) => fmt(iso, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })
const vendeur = (u: string) => (u.includes('ticketmaster') ? 'Ticketmaster' : u.includes('leclerc') ? 'E.Leclerc Billetterie' : u.includes('francebillet') ? 'France Billet' : u.includes('billetreduc') ? 'BilletRéduc' : 'la billetterie officielle')
/* dates vendues sur Billetweb : la boutique s'ouvre dans le site au lieu d'une nouvelle page */
const BILLETWEB: Record<string, { event: string; ville: string; dates: string[]; px: number }> = {
  'jungle-book': { event: 'livre-de-la-jungle', ville: 'Paris', px: 20, dates: ['2027-02-06', '2027-02-07', '2027-02-08', '2027-02-13', '2027-02-14', '2027-02-15', '2027-02-20', '2027-02-21'] },
}
const boutique = (id: string, d?: D) => { const b = BILLETWEB[id]; return b && d && d.ville === b.ville && b.dates.includes(d.iso.slice(0, 10)) ? `https://www.billetweb.fr/shop.php?event=${b.event}` : '' }
const EN_TOURNEE = SHOWS.filter((s) => s.dates.length).sort((a, b) => a.dates[0].iso.localeCompare(b.dates[0].iso))
const BIENTOT = SHOWS.filter((s) => !s.dates.length)
const TOUTES = SHOWS.flatMap((s) => s.dates.map((d) => ({ ...d, id: s.id }))).sort((a, b) => a.iso.localeCompare(b.iso) || a.h.localeCompare(b.h))
const NB_VILLES = new Set(TOUTES.map((d) => d.ville)).size
const calme = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches
const H2 = 'text-[clamp(40px,5vw,80px)] font-[650] leading-[.92] tracking-[-0.045em]'
const BTN = 'appui bg-[rgb(var(--ink))] px-7 py-4 text-[16px] font-semibold text-[rgb(var(--bg))] hover:opacity-85'

/* prix relevés sur les billetteries officielles (mêmes valeurs que sarahprod.com au 22/12/2026) */
type Px = { n: number; des: boolean; note?: string }
const PX_DATE: Record<string, Px> = {
  'dirty-dancing|Melun': { n: 49, des: false }, 'dirty-dancing|Sanary-sur-Mer': { n: 49.2, des: false },
  'dirty-dancing|Péronne': { n: 39, des: true }, 'dirty-dancing|Compiègne': { n: 39, des: true },
  'dirty-dancing|Saint-Grégoire': { n: 49, des: false }, 'dirty-dancing|Châteauneuf-sur-Isère': { n: 62, des: true },
  'dirty-dancing|Beauvais': { n: 39, des: true }, 'dirty-dancing|Arras': { n: 39, des: true }, 'dirty-dancing|Lille': { n: 29, des: true },
}
const PX_SHOW: Record<string, Px> = { flashdance: { n: 49, des: false }, sardou: { n: 39, des: true } }
const prix = (id: string, d: D): Px | null => {
  if (boutique(id, d)) return { n: BILLETWEB[id].px, des: false }
  if (id === 'jungle-book' && d.ville === 'Paris') return d.iso >= '2026-12-19' && d.iso <= '2027-01-02' ? { n: 14.75, des: true, note: 'au lieu de 29,50 €, -50 % sur BilletRéduc' } : null
  return d.px || PX_DATE[`${id}|${d.ville}`] || PX_SHOW[id] || null
}
const euros = (n: number) => (n % 1 ? n.toFixed(2).replace('.', ',') : String(n))
const pxTxt = (p: Px | null) => (p ? `${p.des ? 'dès ' : ''}${euros(p.n)} €` : '')
/* teasers écartés : Dirty Dancing (vidéo IA avec filigrane Hailuo, visages façon acteurs du film), Livre de la Jungle (annonce « vacances de Toussaint », périmée) */
const VID: Record<string, string> = { 'jungle-book': 'jungle-book', flashdance: 'flashdance', grease: 'grease', 'mamma-mia': 'mamma-mia', sardou: 'sardou', gitans: 'gitans', pinocchio: 'pinocchio' }
const courte = (iso: string) => fmt(iso, { weekday: 'short', day: 'numeric', month: 'short' })
/* compte à rebours réel jusqu'à la date, calculé chez le visiteur (jamais une fausse urgence) */
const jours = (iso: string) => { const t = new Date(); t.setHours(0, 0, 0, 0); return Math.round((new Date(iso + 'T00:00:00').getTime() - t.getTime()) / 864e5) }
const jMoins = (iso: string) => { const j = jours(iso); return j <= 0 ? 'Jour J' : j === 1 ? 'Demain' : `J-${j}` }
const dansJ = (iso: string) => { const j = jours(iso); return j <= 0 ? 'aujourd\u2019hui' : j === 1 ? 'demain' : `dans ${j} jours` }

/* rideau : les trois coups au chargement, puis rideau entre les pages */
/* fin prévue du rideau : les animations de la page démarrent juste avant qu'il soit ouvert */
let finRideau = 0
const attente = (decalage = 0) => Math.max(0, (finRideau - performance.now()) / 1000 - 0.25 + decalage)
const depuisPub = new URLSearchParams(location.search).has('ville')

function Rideau({ fermer }: { fermer: number }) {
  const r = useRef<HTMLDivElement>(null)
  const premier = useRef(true)
  useGSAP(() => {
    if (calme()) { gsap.set(r.current, { autoAlpha: 0 }); return }
    const tl = gsap.timeline()
    if (premier.current) {
      premier.current = false
      /* les trois coups seulement à la première visite ; depuis une pub, la personne veut sa date tout de suite */
      if (depuisPub) tl.set('.coups', { autoAlpha: 0 })
      else tl.set('.coup', { scaleY: 0, autoAlpha: 0 }).to('.coup', { scaleY: 1, autoAlpha: 1, duration: 0.16, stagger: 0.28, ease: 'power4.out' }).to('.coups', { autoAlpha: 0, duration: 0.2 }, '+=0.2')
    } else {
      tl.set('.coups', { autoAlpha: 0 }).set(r.current, { autoAlpha: 1 }).fromTo('.pan', { xPercent: (i) => (i ? 100 : -100) }, { xPercent: 0, duration: 0.34, ease: 'power3.inOut' })
    }
    tl.to('.pan', { xPercent: (i) => (i ? 100 : -100), duration: depuisPub && fermer === 0 ? 0.55 : 0.7, ease: 'expo.inOut' }).set(r.current, { autoAlpha: 0 })
    finRideau = performance.now() + tl.duration() * 1000
  }, { dependencies: [fermer], scope: r })
  return (
    <div ref={r} aria-hidden="true" className="pointer-events-none fixed inset-0 z-50">
      <div className="pan absolute inset-y-0 left-0 w-1/2 bg-[rgb(var(--bg))]" />
      <div className="pan absolute inset-y-0 right-0 w-1/2 bg-[rgb(var(--bg))]" />
      <div className="coups absolute inset-0 flex items-center justify-center gap-5">
        {[0, 1, 2].map((i) => <span key={i} className="coup block h-16 w-[3px] origin-bottom bg-[rgb(var(--ink))]" />)}
      </div>
    </div>
  )
}

/* image qui se développe en pixels */
function Pixel({ src, className }: { src: string; className?: string }) {
  const c = useRef<HTMLCanvasElement>(null)
  useEffect(() => {
    const cv = c.current!; const ctx = cv.getContext('2d')!; const img = new Image(); img.src = src
    const st = { p: calme() ? 1 : 0.02 }
    const draw = () => {
      if (!img.naturalWidth) return
      const W = (cv.width = cv.clientWidth * 1.5), H = (cv.height = cv.clientHeight * 1.5)
      const s = Math.max(W / img.naturalWidth, H / img.naturalHeight), iw = img.naturalWidth * s, ih = img.naturalHeight * s
      const k = Math.max(0.01, st.p)
      ctx.imageSmoothingEnabled = st.p > 0.95
      ctx.clearRect(0, 0, W, H); ctx.drawImage(img, ((W - iw) / 2) * k, ((H - ih) / 2) * k, iw * k, ih * k)
      if (k < 1) { const w = Math.max(2, Math.round(W * k)), h = Math.max(2, Math.round(H * k)); ctx.drawImage(cv, 0, 0, w, h, 0, 0, W, H) }
    }
    img.onload = () => { draw(); if (!calme()) gsap.to(st, { p: 1, duration: 0.9, ease: 'steps(9)', onUpdate: draw }) }
    return () => { img.onload = null }
  }, [src])
  return <canvas ref={c} className={className} aria-hidden="true" />
}

/* logo : l'étoile Sarah Prod d'origine sur le site, aux couleurs du spectacle sur sa page */
function Etoile({ spec }: { spec: string }) {
  if (!spec) return <img src="/n/img/etoile.png" alt="" width={24} height={24} className="h-6 w-6 shrink-0" />
  const m = 'url(/n/img/etoile.png) center / contain no-repeat'
  return <span aria-hidden="true" className="h-6 w-6 shrink-0 bg-[rgb(var(--acc))]" style={{ WebkitMask: m, mask: m }} />
}

function Nav({ go, page }: { go: (p: Page) => void; page: Page }) {
  const [blanc, setBlanc] = useState(() => document.documentElement.classList.contains('blanc'))
  const [bas, setBas] = useState(false)
  useEffect(() => { const f = () => setBas(window.scrollY > 40); f(); window.addEventListener('scroll', f, { passive: true }); return () => window.removeEventListener('scroll', f) }, [])
  const fond = () => { const v = !blanc; const bascule = () => { document.documentElement.classList.toggle('blanc', v); flushSync(() => setBlanc(v)) }; const d = document as Document & { startViewTransition?: (f: () => void) => unknown }; if (d.startViewTransition && !calme()) d.startViewTransition(bascule); else bascule(); try { localStorage.setItem('fond', v ? 'blanc' : 'noir') } catch { /* stockage indisponible */ } }
  const spec = page.p === 'spectacle' ? page.id : ''
  /* menu plein écran sur téléphone */
  const [menu, setMenu] = useState(false)
  useEffect(() => {
    if (!menu) return
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') setMenu(false) }
    document.body.style.overflow = 'hidden'; window.addEventListener('keydown', k)
    return () => { document.body.style.overflow = ''; window.removeEventListener('keydown', k) }
  }, [menu])
  const L: [string, Page, string][] = [['Spectacles', { p: 'accueil' }, 'accueil'], ['Programme', { p: 'programme' }, 'programme'], ['Actualités', { p: 'actus' }, 'actus'], ['À propos', { p: 'apropos' }, 'apropos'], ['Programmateurs', { p: 'pros' }, 'pros']]
  return (
    <header style={spec ? scene(spec) : undefined} className={`fixed inset-x-0 top-0 z-40 text-[rgb(var(--ink))] entete ${spec ? 'bg-[rgb(var(--bg))]' : bas ? 'bg-[rgb(var(--bg)/.92)] backdrop-blur-md' : ''} ${bas ? 'shadow-[0_1px_0_rgb(var(--ink)/.12)]' : ''}`}>
      <div className="mx-auto flex max-w-[1440px] items-center justify-between gap-4 px-6 py-3.5 md:px-12">
        {/* sur une page spectacle, une fois qu'on descend, le nom du spectacle remplace « Sarah Prod » : on sait toujours où on est */}
        {spec && bas
          ? <button onClick={() => window.scrollTo({ top: 0, behavior: calme() ? 'auto' : 'smooth' })} className="apparait flex min-w-0 items-center gap-2 text-left text-[19px] font-semibold tracking-[-0.02em]"><Etoile spec={spec} /><span className="truncate">{NOM[spec]}</span></button>
          : <A to={{ p: 'accueil' }} className="flex items-center gap-2 whitespace-nowrap text-[19px] font-semibold tracking-[-0.02em]"><Etoile spec={spec} />Sarah Prod</A>}
        <nav aria-label="Navigation principale" className="flex items-center gap-3 text-[15px] md:gap-7">
          <div className={`entete-liens flex items-center gap-5 md:gap-7 ${bas ? 'pointer-events-none -translate-y-1.5 opacity-0' : ''}`} aria-hidden={bas || undefined}>
            {L.map(([l, p, k]) => (
              <A to={p} key={l} tabIndex={bas ? -1 : 0}  aria-current={page.p === k ? 'page' : undefined} className="hidden underline-offset-[6px] hover:underline aria-[current=page]:underline md:block">{l}</A>
            ))}
            <button tabIndex={bas ? -1 : 0} onClick={fond} className="hidden whitespace-nowrap underline-offset-[6px] hover:underline md:block">{blanc ? 'Fond noir' : 'Fond blanc'}</button>
          </div>
          <A to={{ p: 'programme' }} className={`appui shrink-0 whitespace-nowrap bg-[rgb(var(--ink))] px-4 py-2.5 text-[rgb(var(--bg))] hover:opacity-85 ${spec && bas ? 'hidden md:block' : ''}`}>Trouver une date</A>
          <button onClick={() => setMenu(true)} aria-expanded={menu} aria-controls="menu-tel" aria-label="Menu" className="appui -mr-2.5 flex h-11 w-11 shrink-0 items-center justify-center md:hidden"><span aria-hidden="true" className="flex w-[22px] flex-col gap-[6px]"><span className="h-[2px] bg-current" /><span className="h-[2px] bg-current" /></span></button>
        </nav>
      </div>
      {menu && createPortal(
        <div style={spec ? scene(spec) : undefined} id="menu-tel" role="dialog" aria-modal="true" aria-label="Menu" className="apparait fixed inset-0 z-50 flex flex-col overflow-y-auto bg-[rgb(var(--bg))] px-6 pb-10 pt-3.5 text-[rgb(var(--ink))] md:hidden">
          <div className="flex items-center justify-between">
            <A to={{ p: 'accueil' }} onClick={() => setMenu(false)} className="flex items-center gap-2 whitespace-nowrap text-[19px] font-semibold tracking-[-0.02em]"><Etoile spec={spec} />Sarah Prod</A>
            <button autoFocus onClick={() => setMenu(false)} className="appui -mr-2 h-11 px-2 text-[15px]">Fermer</button>
          </div>
          <nav aria-label="Menu" className="mt-12 flex flex-col">
            {[...L, ['Contact', { p: 'contact' }, 'contact'] as [string, Page, string]].map(([l, p, k], i) => (
              <A key={l} to={p} onClick={() => setMenu(false)} aria-current={page.p === k ? 'page' : undefined} style={{ animationDelay: `${i * 40}ms` }}
                className="menu-l border-b border-[rgb(var(--ink)/.12)] py-4 text-[34px] font-[650] leading-none tracking-[-0.04em] aria-[current=page]:text-[rgb(var(--ink)/.55)]">{l}</A>
            ))}
          </nav>
          <A to={{ p: 'programme' }} onClick={() => setMenu(false)} className={`${BTN} mt-10 self-start`}>Trouver une date</A>
          <div className="mt-auto flex items-end justify-between gap-6 pt-12 text-[15px] text-[rgb(var(--ink)/.65)]">
            <p><a href="mailto:info@sarahprod.com" className="underline underline-offset-4">info@sarahprod.com</a><br /><a href="tel:+33782130742" className="underline underline-offset-4">07 82 13 07 42</a></p>
            <button onClick={fond} className="underline underline-offset-4">{blanc ? 'Fond noir' : 'Fond blanc'}</button>
          </div>
        </div>, document.body
      )}
    </header>
  )
}

/* déclenche une animation quand l'élément entre à l'écran (fonctionne aussi dans l'aperçu sur téléphone, où le défilement se fait hors de la page) */
const vu = (el: Element | null, jouer: () => void, seuil = 0.2) => {
  if (!el) return
  const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { jouer(); io.disconnect() } }, { threshold: seuil })
  io.observe(el)
}
const tel = () => !window.matchMedia('(min-width: 768px)').matches

/* fond du haut : un rideau de scène en velours aux couleurs Sarah Prod (nuit, violet, reflets jaunes) qui ondule doucement ;
   une lumière de scène chaude glisse dessus et suit la souris sur ordinateur. WebGL à demi-résolution, arrêté hors écran,
   onglet caché ou mouvement réduit (image fixe). Sans WebGL, le dégradé CSS du conteneur reste visible. */
const RIDEAU_FS = `#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 R;uniform float T;uniform vec2 M;uniform float O;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){
 vec2 uv=gl_FragCoord.xy/R;float asp=R.x/R.y;vec2 q=vec2(uv.x*asp,uv.y);float bas=1.-uv.y;
 float sway=sin(T*.35+uv.y*2.2)*.035*bas*bas+sin(uv.x*2.3+T*.4)*.012*bas;float x=q.x+sway;
 float dens=mix(24.,38.,smoothstep(.1,1.,uv.y));
 float f=x*dens+1.2*sin(uv.y*1.7+x*2.1+T*.22)+.9*sin(x*3.1+T*.11)+.6*sin(x*1.7-uv.y*1.3+T*.07);
 float pli=.5+.5*sin(f),pli2=.5+.5*sin(f*2.31+1.7);float sh=pow(pli,1.6)*.8+pli2*.2;
 vec3 nuit=vec3(.043,.027,.149),vio=vec3(.357,.235,.835),jau=vec3(.988,.871,.008);
 vec2 L=vec2(M.x*asp,M.y);float d=length(q-L);float lum=exp(-d*d*1.6)*1.45+.34;
 vec3 c=mix(nuit*.5,vio*1.05,sh*lum);c+=jau*pow(sh,7.)*lum*.7;c+=vec3(1.,.82,.45)*exp(-d*d*9.)*.12;
 float rampe=smoothstep(.22,0.,uv.y);c+=jau*rampe*.10*(.6+.4*sin(T*1.3+uv.x*20.));
 c*=1.-.55*pow(length((uv-.5)*vec2(1.,1.2)),2.);c+=(h(gl_FragCoord.xy+fract(T)*97.)-.5)*.06;
 gl_FragColor=vec4(c*O,1.);}`
function Velours() {
  const cv = useRef<HTMLCanvasElement>(null)
  useEffect(() => {
    const c = cv.current!, gl = c.getContext('webgl', { antialias: false })
    if (!gl) return
    const sh = (t: number, src: string) => { const o = gl.createShader(t)!; gl.shaderSource(o, src); gl.compileShader(o); return o }
    const pr = gl.createProgram()!
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, RIDEAU_FS)); gl.linkProgram(pr); gl.useProgram(pr)
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW)
    const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0)
    const uR = gl.getUniformLocation(pr, 'R'), uT = gl.getUniformLocation(pr, 'T'), uM = gl.getUniformLocation(pr, 'M'), uO = gl.getUniformLocation(pr, 'O')
    const zone = c.parentElement!, k = tel() ? 0.5 : 0.6, fixe = calme()
    let raf = 0, actif = true, op = fixe ? 1 : 0, souris = false
    const t0 = performance.now(), m = { x: 0.72, y: 0.78 }, vise = { x: 0.72, y: 0.78 }
    const taille = () => { const r = zone.getBoundingClientRect(); c.width = Math.max(2, r.width * k); c.height = Math.max(2, r.height * k); gl.viewport(0, 0, c.width, c.height) }
    const rendu = (now: number) => {
      const t = (now - t0) / 1000
      if (!souris) { vise.x = 0.68 + Math.sin(t * 0.13) * 0.18; vise.y = 0.72 + Math.cos(t * 0.11) * 0.12 }
      m.x += (vise.x - m.x) * 0.04; m.y += (vise.y - m.y) * 0.04; if (op < 1) op = Math.min(1, op + 0.012)
      gl.uniform2f(uR, c.width, c.height); gl.uniform1f(uT, t); gl.uniform2f(uM, m.x, m.y); gl.uniform1f(uO, op); gl.drawArrays(gl.TRIANGLES, 0, 3)
    }
    const boucle = (now: number) => { rendu(now); if (actif) raf = requestAnimationFrame(boucle) }
    taille()
    const ro = new ResizeObserver(() => { taille(); if (fixe) rendu(t0 + 8000) }); ro.observe(zone)
    if (fixe) { rendu(t0 + 8000); return () => ro.disconnect() }
    const io = new IntersectionObserver(([e]) => { const v = e.isIntersecting && !document.hidden; if (v && !actif) { actif = true; raf = requestAnimationFrame(boucle) } else if (!v) { actif = false; cancelAnimationFrame(raf) } }); io.observe(zone)
    const vis = () => { if (document.hidden) { actif = false; cancelAnimationFrame(raf) } else if (!actif) { actif = true; raf = requestAnimationFrame(boucle) } }
    document.addEventListener('visibilitychange', vis)
    const bouge = (e: PointerEvent) => { if (e.pointerType !== 'mouse') return; const r = c.getBoundingClientRect(), y = (e.clientY - r.top) / r.height; if (y < 0 || y > 1) { souris = false; return } souris = true; vise.x = (e.clientX - r.left) / r.width; vise.y = 1 - y }
    window.addEventListener('pointermove', bouge, { passive: true })
    raf = requestAnimationFrame(boucle)
    return () => { actif = false; cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); document.removeEventListener('visibilitychange', vis); window.removeEventListener('pointermove', bouge) }
  }, [])
  return <canvas ref={cv} className="absolute inset-0 h-full w-full" />
}

/* variante « lever de rideau » : un vrai rideau de théâtre rouge, avec lambrequin et frange, qui s'ouvre au chargement
   (après les trois coups) sur une scène éclairée par une poursuite ; les pans ondulent et se resserrent à l'embrasse.
   (la variante velours violet, Velours, reste au-dessus, prête à être remise) */
const SCENE_FS = `precision mediump float;uniform vec2 R;uniform float T;uniform float OUV;uniform vec2 M;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 velours(float u,float y,float s){
 float f=u*6.2831*8.+.6*sin(y*3.+T*.5+s)+1.2*n(vec2(u*6.,y*1.5+T*.08+s));
 float sh=pow(.5+.5*sin(f),1.3)*.85+.15*(.5+.5*sin(f*2.2+1.));
 vec3 c=mix(vec3(.09,.0,.015),vec3(.62,.03,.07),sh);c+=vec3(1.,.45,.3)*pow(sh,12.)*.35;return c;}
void main(){
 vec2 uv=gl_FragCoord.xy/R;float y=uv.y;
 vec3 c=vec3(.02,.012,.02);
 vec2 sp=vec2(.5+(M.x-.5)*.25,.16);float d=length((uv-sp)*vec2(1.,3.2));
 c+=vec3(1.,.85,.6)*exp(-d*d*9.)*.55*OUV;
 float faisc=exp(-pow((uv.x-sp.x-(1.-y)*.0)/(.10+.18*(1.-y)),2.))*smoothstep(.15,1.,y)*.10*OUV;c+=vec3(1.,.9,.75)*faisc*(.8+.4*n(vec2(uv.x*6.,y*3.-T*.2)));
 float emb=exp(-pow((y-.36)/.2,2.))*.42*OUV;
 float sway=.012*sin(T*.7+y*4.)*(1.-y);
 float L=mix(.5,.13,OUV)*(1.-emb)+sway;
 float Rr=1.-mix(.5,.13,OUV)*(1.-emb)+sway*.8;
 float hem=smoothstep(0.,.05,y);
 if(uv.x<L){float u=uv.x/L;vec3 v=velours(u,y,0.);v*=mix(1.,.35,smoothstep(.75,1.,u)*OUV);c=v;}
 else if(uv.x>Rr){float u=(1.-uv.x)/(1.-Rr);vec3 v=velours(u,y,3.);v*=mix(1.,.35,smoothstep(.75,1.,u)*OUV);c=v;}
 else{float o=min(uv.x-L,Rr-uv.x);c*=smoothstep(0.,.06,o)*.6+.4;}
 float vb=.84+.025*abs(sin(uv.x*3.1416*7.));
 if(y>vb){float f=uv.x*6.2831*14.+2.*sin(uv.x*3.1416*7.);float sh=.5+.5*sin(f);sh=pow(sh,1.2)*(.6+.4*smoothstep(vb,1.,y));
  c=mix(vec3(.08,0.,.012),vec3(.55,.03,.06),sh);c+=vec3(1.,.5,.3)*pow(sh,12.)*.3;}
 float fr=smoothstep(.012,0.,abs(y-vb+.004));c=mix(c,vec3(.99,.87,.01)*(.55+.45*n(vec2(uv.x*220.,1.))),fr*.9);
 c*=1.-.35*pow(length((uv-vec2(.5,.45))*vec2(1.,1.3)),2.);
 c+=(h(gl_FragCoord.xy+fract(T)*97.)-.5)*.04;
 gl_FragColor=vec4(c,1.);}`
function LeverRideau() {
  const cv = useRef<HTMLCanvasElement>(null)
  useEffect(() => {
    const c = cv.current!, gl = c.getContext('webgl', { antialias: false })
    if (!gl) return
    const sh = (t: number, src: string) => { const o = gl.createShader(t)!; gl.shaderSource(o, src); gl.compileShader(o); return o }
    const pr = gl.createProgram()!
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, SCENE_FS)); gl.linkProgram(pr); gl.useProgram(pr)
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW)
    const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0)
    const uR = gl.getUniformLocation(pr, 'R'), uT = gl.getUniformLocation(pr, 'T'), uO = gl.getUniformLocation(pr, 'OUV'), uM = gl.getUniformLocation(pr, 'M')
    const zone = c.parentElement!, k = tel() ? 0.55 : 0.65, fixe = calme()
    const etat = { ouv: fixe ? 1 : 0 }, m = { x: 0.5 }, vise = { x: 0.5 }
    let raf = 0, actif = true
    const t0 = performance.now()
    const taille = () => { const r = zone.getBoundingClientRect(); c.width = Math.max(2, r.width * k); c.height = Math.max(2, r.height * k); gl.viewport(0, 0, c.width, c.height) }
    const rendu = (now: number) => { const t = (now - t0) / 1000; m.x += (vise.x - m.x) * 0.05; gl.uniform2f(uR, c.width, c.height); gl.uniform1f(uT, t); gl.uniform1f(uO, etat.ouv); gl.uniform2f(uM, m.x, 0.5); gl.drawArrays(gl.TRIANGLES, 0, 3) }
    const boucle = (now: number) => { rendu(now); if (actif) raf = requestAnimationFrame(boucle) }
    taille()
    const ro = new ResizeObserver(() => { taille(); if (fixe) rendu(t0 + 5000) }); ro.observe(zone)
    if (fixe) { rendu(t0 + 5000); return () => ro.disconnect() }
    /* le rideau s'ouvre juste après les trois coups */
    const tw = gsap.to(etat, { ouv: 1, duration: 2.4, ease: 'power3.inOut', delay: attente(0.1) })
    const io = new IntersectionObserver(([e]) => { const v = e.isIntersecting && !document.hidden; if (v && !actif) { actif = true; raf = requestAnimationFrame(boucle) } else if (!v) { actif = false; cancelAnimationFrame(raf) } }); io.observe(zone)
    const vis = () => { if (document.hidden) { actif = false; cancelAnimationFrame(raf) } else if (!actif) { actif = true; raf = requestAnimationFrame(boucle) } }
    document.addEventListener('visibilitychange', vis)
    const bouge = (e: PointerEvent) => { if (e.pointerType !== 'mouse') return; const r = c.getBoundingClientRect(); vise.x = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)) }
    window.addEventListener('pointermove', bouge, { passive: true })
    raf = requestAnimationFrame(boucle)
    return () => { actif = false; cancelAnimationFrame(raf); tw.kill(); ro.disconnect(); io.disconnect(); document.removeEventListener('visibilitychange', vis); window.removeEventListener('pointermove', bouge) }
  }, [])
  return <canvas ref={cv} className="absolute inset-0 h-full w-full" />
}

/* rideau épuré : deux pans rouges unis (plis très doux, sans dorure ni effet 3D) qui s'ouvrent après les trois coups
   et restent en fine bordure de chaque côté de la scène. Seul transform bouge. */
function RideauSimple() {
  const r = useRef<HTMLDivElement>(null)
  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      gsap.from('.pan-g', { xPercent: 0, duration: 1.8, ease: 'power3.inOut', delay: attente(0.05) })
      gsap.from('.pan-d', { xPercent: 0, duration: 1.8, ease: 'power3.inOut', delay: attente(0.05) })
    })
    return () => mm.revert()
  }, { scope: r })
  const tissu = 'repeating-linear-gradient(90deg,#6d0a13 0,#8e111c 18px,#760c16 36px,#8a101b 54px,#6d0a13 72px)'
  return (
    <div ref={r} className="absolute inset-0 overflow-hidden bg-[#070707]">
      <div className="pan-g absolute inset-y-0 left-0 w-1/2 [transform:translateX(-88%)]" style={{ background: tissu }} />
      <div className="pan-d absolute inset-y-0 right-0 w-1/2 [transform:translateX(88%)]" style={{ background: tissu }} />
    </div>
  )
}

function Accueil({ go }: { go: (p: Page) => void }) {
  const root = useRef<HTMLDivElement>(null)
  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      const t = SplitText.create('.h1', { type: 'lines', mask: 'lines' })
      gsap.from(t.lines, { yPercent: 105, duration: 1.1, stagger: 0.09, ease: 'expo.out', delay: attente(0.1) })
      gsap.from('.h-sub > *', { y: 24, duration: 0.9, stagger: 0.08, delay: attente(1.2), ease: 'power3.out' })
      gsap.from('.h-mur > div', { autoAlpha: 0, yPercent: 8, duration: 1.2, stagger: 0.12, delay: attente(), ease: 'expo.out' })
      gsap.to('.h-defile', { xPercent: -50, duration: 60, ease: 'none', repeat: -1 })
      gsap.utils.toArray<HTMLElement>('.reveal').forEach((el) => { const t = gsap.from(el, { y: 60, autoAlpha: 0, duration: 1, ease: 'expo.out', paused: true }); vu(el, () => t.play(), 0.1) })
    })
    return () => mm.revert()
  }, { scope: root })

  return (
    <div ref={root}>
      <section className="relative overflow-hidden">
        {/* fond du haut : rideau de scène en velours animé ; les affiches passent au second plan, plus bas */}
        <div className="h-mur pointer-events-none absolute inset-0 overflow-hidden bg-[radial-gradient(120%_90%_at_75%_10%,#2a1a6e,#0b0726_60%,#050310)]" aria-hidden="true">
          <Velours />
          <div className="voile absolute inset-0" />
        </div>
        <div className="relative mx-auto flex min-h-[64svh] max-w-[1440px] flex-col justify-end px-6 pb-16 pt-32 md:min-h-[72svh] md:px-12 md:pb-20">
          <div className="max-w-[760px]">
            <h1 className="h1 text-[clamp(48px,6.4vw,104px)] font-[650] leading-[.94] tracking-[-0.045em]">Comédies musicales en tournée<span className="mt-4 block text-[clamp(22px,2.4vw,36px)] font-semibold tracking-[-0.03em] text-[rgb(var(--ink)/.6)]">{TOUTES.length} dates dans {NB_VILLES} villes</span></h1>
            <div className="h-sub mt-10 flex flex-wrap gap-3">
              <a href="#spectacles" onClick={(e) => { e.preventDefault(); document.getElementById('spectacles')?.scrollIntoView({ behavior: calme() ? 'auto' : 'smooth' }) }} className={BTN}>Voir les spectacles</a>
              <A to={{ p: 'programme' }} className="appui inline-flex min-h-[52px] items-center border border-[rgb(var(--ink)/.55)] px-7 text-[16px] font-semibold hover:border-[rgb(var(--ink))]">Voir toutes les dates</A>
            </div>
          </div>
        </div>
      </section>

      <Selecteur go={go} />
      <OnYVa />

      <section className="bg-[rgb(var(--bg))]">
        <div className="mx-auto max-w-[1440px] px-6 py-32 md:px-12">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <h2 className={H2}>Prochains spectacles à l'affiche</h2>
            <p className="max-w-[36ch] text-[17px] text-[rgb(var(--ink)/.60)]">Ces spectacles restent dans le noir jusqu'à l'annonce de leurs dates.</p>
          </div>
          <div className="mt-8 grid grid-cols-5 gap-2 md:mt-12 md:gap-6">
            {BIENTOT.map((s) => (
              <A to={{ p: 'spectacle', id: s.id }} key={s.id}  className="reveal group min-w-0 text-left">
                <div className="overflow-hidden"><img src={aff(s.id)} alt={`Affiche ${s.titre}`} loading="lazy" className="aspect-[2/3] w-full object-cover grayscale transition duration-700 group-hover:scale-[1.03] group-hover:grayscale-0" /></div>
                <p className="mt-2 text-[12px] font-semibold leading-tight md:mt-4 md:text-[17px]">{NOM[s.id]}</p>
                <p className="hidden text-[15px] text-[rgb(var(--ink)/.55)] md:block">{s.genre}</p>
              </A>
            ))}
          </div>
        </div>
      </section>
      <Actus court />

      {/* bandeau « Notre histoire » : les affiches des productions passées défilent derrière, renvoie vers la page À propos */}
      <section className="relative overflow-hidden bg-[rgb(var(--bg))]">
        <div className="h-defile absolute inset-y-0 left-0 flex w-max gap-3 opacity-[.22]" aria-hidden="true">
          {[...HIST, ...HIST].map(([f], i) => <img key={i} src={`/n/img/hist/${f}.jpg`} alt="" loading="lazy" className="h-full w-auto object-cover grayscale" />)}
        </div>
        <div className="absolute inset-0 bg-[rgb(var(--bg)/.45)]" />
        <div className="reveal relative mx-auto flex min-h-[70svh] max-w-[1440px] flex-col justify-end px-6 py-20 md:px-12">
          <p className="text-[16px] text-[rgb(var(--ink)/.65)]">Notre histoire</p>
          <h2 className="mt-3 max-w-[16ch] text-[clamp(44px,6.5vw,112px)] font-[650] leading-[.92] tracking-[-0.05em]">Plus de quinze ans de levers de rideau.</h2>
          <p className="mt-8 max-w-[58ch] text-[18px] leading-[1.55] text-[rgb(var(--ink)/.80)]">Comédies musicales, concerts hommage et spectacles en famille, créés et joués en tournée en France et en Belgique.</p>
          <A to={{ p: 'apropos' }} className={`${BTN} mt-8 self-start`}>Découvrir notre histoire</A>
        </div>
      </section>
    </div>
  )
}

/* « Alors, on y va ? » : les 3 prochaines dates (une par spectacle) en paquet de billets ; le fond prend la couleur du billet du dessus */
/* couleur du billet : celle qui distingue le mieux chaque spectacle (Flashdance en bleu de son affiche, Dirty Dancing en rose) */
const BILLET: Record<string, string> = { flashdance: '74 163 255', 'dirty-dancing': '255 64 160', 'jungle-book': '214 224 74', grease: '242 84 98', sardou: '217 178 122', 'mamma-mia': '240 160 97' }
const POSE = [{ x: 0, y: 0, r: -3 }, { x: 22, y: -26, r: 5 }, { x: 44, y: -52, r: -8 }]
function OnYVa() {
  const root = useRef<HTMLElement>(null)
  const T = EN_TOURNEE.slice(0, 3).map((x) => ({ ...x.dates[0], id: x.id }))
  const [haut, setHaut] = useState(0)
  const rang = (i: number) => (i - haut + T.length) % T.length
  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      const t = SplitText.create('.oy-h', { type: 'lines', mask: 'lines' })
      const tl = gsap.timeline({ paused: true })
      tl.from(t.lines, { yPercent: 105, duration: 1, stagger: 0.08, ease: 'expo.out' })
        .from('.oy-b', { y: 220, rotation: (i: number) => [-28, 22, -14][i], duration: 1.1, stagger: 0.12, ease: 'back.out(1.3)' }, 0.1)
        .from('.oy-p', { autoAlpha: 0, y: 12, duration: 0.6, ease: 'power3.out' }, 0.5)
      vu(root.current, () => tl.play(), 0.2)
    })
    return () => mm.revert()
  }, { scope: root })
  if (!T.length) return null
  const d0 = T[haut]
  const suivant = () => setHaut((h) => (h + 1) % T.length)
  return (
    <section ref={root} style={scene(d0.id)} aria-labelledby="oy-t" className="relative overflow-hidden bg-[rgb(var(--bg))] text-[rgb(var(--ink))] transition-colors duration-700">
      <div className="mx-auto grid max-w-[1440px] gap-14 px-6 pb-24 pt-16 md:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] md:items-center md:px-12 md:py-32">
        <div>
          <h2 id="oy-t" className="oy-h pb-[.08em] text-[clamp(64px,10.5vw,176px)] font-[800] italic leading-[.96] tracking-[-0.055em]">Alors, on y <span className="whitespace-nowrap"><span className="text-[rgb(var(--acc))]">va</span>{'\u00a0'}?</span></h2>
        </div>
        <div className="relative">
          <ol className="relative mx-auto h-[330px] w-full max-w-[440px] list-none sm:h-[360px]" aria-label="Prochaines dates">
            {T.map((d, i) => {
              const r = rang(i), po = POSE[r], px = prix(d.id, d)
              return (
                <li key={d.id} className="oy-b absolute inset-x-0 bottom-0" style={{ zIndex: 10 - r }}>
                  <a href={d.lien || undefined} target="_blank" rel="noopener" data-ville={d.ville} data-s={d.id} tabIndex={r === 0 ? 0 : -1} aria-hidden={r === 0 ? undefined : true}
                    style={{ ...scene(d.id), ['--acc' as string]: BILLET[d.id] || (TEINTE[d.id] || [])[1], transform: `translate(${po.x}px,${po.y}px) rotate(${po.r}deg)` }}
                    className="appui-l grid min-h-[230px] grid-cols-[minmax(0,1fr)_86px] bg-[rgb(var(--acc))] text-[rgb(var(--bg))] shadow-[0_24px_60px_rgba(0,0,0,.5)] transition-transform duration-500 [transition-timing-function:cubic-bezier(.2,.8,.2,1)] focus-visible:outline focus-visible:outline-[3px] focus-visible:outline-offset-4 focus-visible:outline-[rgb(var(--ink))]">
                    <span className="flex min-w-0 flex-col p-5">
                      <span className="text-[14px] font-semibold">{NOM[d.id]}</span>
                      <span className="mt-1 truncate text-[clamp(34px,5vw,46px)] font-[800] italic leading-none tracking-[-0.04em]">{d.ville}</span>
                      <span className="mt-2 text-[16px] font-semibold first-letter:uppercase">{longue(d.iso)}{d.h ? `, ${d.h}` : ''}</span>
                      <span className="text-[15px]">{d.salle || 'Salle indiquée sur la billetterie'}</span>
                      <span className="mt-auto pt-4 text-[15px] font-semibold">{px ? `${pxTxt(px)} hors frais` : 'Prix sur la billetterie'}</span>
                    </span>
                    <span className="flex flex-col items-center justify-between border-l-[3px] border-dashed border-[rgb(var(--bg)/.45)] py-5">
                      <span aria-hidden="true" className="text-[20px]">✶</span>
                      <span className={`whitespace-nowrap font-[800] leading-none tracking-[-0.04em] [writing-mode:vertical-rl] rotate-180 ${jours(d.iso) > 1 ? 'text-[30px]' : 'text-[22px]'}`}>{jMoins(d.iso)}</span>
                      <span className="text-[13px] font-semibold">J'y vais</span>
                    </span>
                  </a>
                </li>
              )
            })}
          </ol>
          <div className="oy-p mt-8 flex flex-wrap items-center justify-center gap-3">
            <button onClick={suivant} className="appui min-h-[48px] border border-[rgb(var(--ink)/.45)] px-6 text-[16px] font-semibold hover:border-[rgb(var(--ink))]">Billet suivant</button>
            <p className="text-[15px] text-[rgb(var(--ink)/.7)]" aria-live="polite">{NOM[d0.id]} à {d0.ville}, {dansJ(d0.iso)}</p>
          </div>
        </div>
      </div>
    </section>
  )
}

/* spectacle par spectacle : une rangée d'onglets (petites affiches), un seul panneau à la couleur du spectacle choisi, sans défilement bloqué */
function Selecteur({ go }: { go: (p: Page) => void }) {
  const [k, setK] = useState(0)
  const panneau = useRef<HTMLDivElement>(null)
  const onglets = useRef<(HTMLButtonElement | null)[]>([])
  const premier = useRef(true)
  /* rangée d'affiches qu'on fait défiler : deux flèches, grisées au bout */
  const rang = useRef<HTMLDivElement>(null)
  const [bout, setBout] = useState<[boolean, boolean]>([true, false])
  const maj = () => { const r = rang.current; if (r) setBout([r.scrollLeft < 4, r.scrollLeft + r.clientWidth > r.scrollWidth - 4]) }
  useEffect(() => { maj(); window.addEventListener('resize', maj); return () => window.removeEventListener('resize', maj) }, [])
  const glisser = (sens: number) => { const r = rang.current; if (r) r.scrollBy({ left: sens * r.clientWidth * 0.8, behavior: calme() ? 'auto' : 'smooth' }) }
  useEffect(() => {
    if (premier.current) { premier.current = false; return }
    if (calme() || !panneau.current) return
    gsap.fromTo(panneau.current.querySelectorAll('.p-in'), { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.42, stagger: 0.04, ease: 'power3.out', overwrite: true })
  }, [k])
  const choisir = (i: number) => { setK(i); onglets.current[i]?.focus(); onglets.current[i]?.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: calme() ? 'auto' : 'smooth' }) }
  const touche = (e: { key: string; preventDefault: () => void }) => {
    const n = EN_TOURNEE.length
    if (e.key === 'ArrowRight') { e.preventDefault(); choisir((k + 1) % n) }
    if (e.key === 'ArrowLeft') { e.preventDefault(); choisir((k - 1 + n) % n) }
  }
  return (
    <section id="spectacles" className="reveal mx-auto max-w-[1440px] scroll-mt-24 px-6 pb-28 pt-16 md:px-12">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <h2 className={H2}>Nos spectacles en tournée</h2>
        <div className="flex items-center gap-4">
          <p className="text-[16px] text-[rgb(var(--ink)/.6)]">{EN_TOURNEE.length} spectacles, {TOUTES.length} dates</p>
          {!(bout[0] && bout[1]) && <div className="flex gap-2">
            {([[-1, 'Spectacles précédents', bout[0]], [1, 'Spectacles suivants', bout[1]]] as const).map(([d, l, off]) => (
              <button key={d} onClick={() => glisser(d)} disabled={off} aria-label={l} className="appui flex h-11 w-11 items-center justify-center border border-[rgb(var(--ink)/.35)] text-[20px] transition-opacity hover:border-[rgb(var(--ink))] disabled:opacity-30">
                <svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" strokeWidth="1.8" style={{ transform: d < 0 ? 'scaleX(-1)' : undefined }}><path d="M3 9h12M10 4l5 5-5 5" /></svg>
              </button>
            ))}
          </div>}
        </div>
      </div>
      <div ref={rang} onScroll={maj} role="tablist" aria-label="Spectacles en tournée" onKeyDown={touche} className="rail -mx-6 mt-8 flex snap-x snap-mandatory scroll-px-6 gap-2 overflow-x-auto px-6 md:mx-0 md:mt-10 md:scroll-px-0 md:px-0">
        {EN_TOURNEE.map((x, i) => (
          <button key={x.id} ref={(el) => { onglets.current[i] = el }} role="tab" id={`ong-${x.id}`} aria-selected={i === k} aria-controls={`pan-${x.id}`} tabIndex={i === k ? 0 : -1} onClick={() => setK(i)}
            style={scene(x.id)} className={`onglet appui-l flex w-[150px] shrink-0 snap-start flex-col items-start gap-3 p-2.5 text-left md:w-auto md:flex-row md:items-center md:gap-3 md:py-2 md:pl-2 md:pr-5 ${i === k ? 'bg-[rgb(var(--bg))] text-[rgb(var(--ink))]' : 'bg-[rgb(var(--ink)/.0)] text-current hover:bg-[rgb(var(--bg)/.12)]'}`}>
            <img src={aff(x.id)} alt="" className="aspect-[2/3] w-full object-cover md:h-14 md:w-auto" />
            <span className="min-w-0"><span className="block text-[15px] font-semibold leading-tight md:whitespace-nowrap md:text-[16px]">{NOM[x.id]}</span><span className={`block whitespace-nowrap text-[13px] md:text-[14px] ${i === k ? 'text-[rgb(var(--ink)/.65)]' : 'opacity-60'}`}>{x.dates.length} dates</span></span>
          </button>
        ))}
      </div>
      <div ref={panneau}>{EN_TOURNEE.map((s, i) => { const phrase = (s.texte[0] || '').split(/(?<=[.!?])\s/)[0]; return (
      <div key={s.id} id={`pan-${s.id}`} role="tabpanel" aria-labelledby={`ong-${s.id}`} hidden={i !== k} style={scene(s.id)} className="panneau mx-[calc(50%-50vw)] bg-[rgb(var(--bg))] text-[rgb(var(--ink))]">
        <div className="mx-auto grid max-w-[1440px] gap-8 px-6 py-10 md:grid-cols-[200px_minmax(0,1fr)] md:gap-12 md:px-12 md:py-16">
          <A to={{ p: 'spectacle', id: s.id }} className="p-in appui-l hidden self-start md:block" aria-label={`Voir ${s.titre}`}><img src={aff(s.id)} alt={`Affiche ${s.titre}`} className="w-full shadow-[0_20px_50px_rgba(0,0,0,.45)]" /></A>
          <div className="min-w-0">
            <p className="p-in text-[15px] text-[rgb(var(--ink)/.65)]">{s.genre}</p>
            <h3 className="p-in mt-1 text-[clamp(34px,4vw,60px)] font-[650] leading-[.95] tracking-[-0.04em]">{NOM[s.id]}</h3>
            {phrase && <p className="p-in mt-4 max-w-[58ch] text-[17px] leading-relaxed text-[rgb(var(--ink)/.8)]">{phrase}</p>}
            <p className="p-in mt-6 text-[18px] font-[650]">{[...new Set(s.dates.slice(0, 4).map((x) => x.iso.slice(0, 4)))].join(' et ')}</p>
            <ul className="mt-1">
              {s.dates.slice(0, 4).map((d) => (
                <li key={d.iso + d.ville} className="p-in"><A to={{ p: 'spectacle', id: s.id, ville: d.ville }} className="appui-l group grid w-full grid-cols-[4.6em_minmax(0,1fr)_auto] items-baseline gap-4 py-3 text-left">
                  <span className="whitespace-nowrap text-[15px] text-[rgb(var(--ink)/.6)]">{fmt(d.iso, { day: 'numeric', month: 'short' })}</span>
                  <span className="min-w-0"><span className="block truncate text-[clamp(20px,2vw,26px)] font-semibold leading-tight transition-transform duration-300 group-hover:translate-x-1">{d.ville}</span><span className="block truncate text-[15px] text-[rgb(var(--ink)/.6)]">{d.salle}</span></span>
                  <span className="text-[clamp(17px,1.6vw,22px)] font-[650] text-[rgb(var(--acc))]">{pxTxt(prix(s.id, d)) || <span className="text-[14px] font-normal text-[rgb(var(--ink)/.6)]">voir billetterie</span>}</span>
                </A></li>
              ))}
            </ul>
            <div className="p-in mt-6 flex flex-wrap items-center gap-3">
              <A to={{ p: 'spectacle', id: s.id }} className={BTN}>{s.dates.length > 4 ? `Les ${s.dates.length} dates` : 'Voir le spectacle'}</A>
              <button onClick={() => choisir((i + 1) % EN_TOURNEE.length)} className="appui px-4 py-4 text-[16px] underline-offset-[6px] hover:underline">Spectacle suivant : {NOM[EN_TOURNEE[(i + 1) % EN_TOURNEE.length].id]}</button>
            </div>
          </div>
        </div>
      </div>
      ) })}</div>
    </section>
  )
}

function Programme({ q0, go }: { q0?: string; go: (p: Page) => void }) {
  const [q, setQ] = useState(q0 || '')
  const [vu, setVu] = useState<string | null>(null)
  const box = useRef<HTMLDivElement>(null)
  const liste = TOUTES.filter((d) => !q || sans(d.ville).includes(sans(q)) || sans(NOM[d.id]).includes(sans(q)))
  useEffect(() => {
    const el = box.current!; const x = gsap.quickTo(el, 'x', { duration: 0.5, ease: 'power3' }), y = gsap.quickTo(el, 'y', { duration: 0.5, ease: 'power3' })
    const m = (e: PointerEvent) => { x(e.clientX + 28); y(e.clientY - 105) }
    window.addEventListener('pointermove', m); return () => window.removeEventListener('pointermove', m)
  }, [])
  let mois = ''
  return (
    <>
    <div className="relative overflow-hidden">
      <div className="prog-mur pointer-events-none absolute inset-y-0 right-0 flex w-full gap-3 opacity-25 md:w-[52%] md:opacity-60" aria-hidden="true">
        {[0, 1, 2].map((c) => {
          const col = EN_TOURNEE.concat(SHOWS.filter((x) => !x.dates.length)).map((x) => x.id)
          const tour = [...col.slice(c * 2), ...col.slice(0, c * 2)]
          return <div key={c} className={`flex min-w-0 flex-1 flex-col gap-3 ${c === 1 ? 'monte' : 'descend'}`}>{[...tour, ...tour].map((id, i) => <img key={i} src={aff(id)} alt="" className="aspect-[2/3] w-full object-cover grayscale" />)}</div>
        })}
      </div>
    <section className="relative mx-auto max-w-[1440px] px-6 pb-16 pt-40 md:px-12">
      <h1 className="text-[clamp(52px,8vw,136px)] font-[650] leading-[.9] tracking-[-0.05em]">Prochaines dates<span className="mt-4 block text-[clamp(22px,2.4vw,36px)] font-semibold tracking-[-0.03em] text-[rgb(var(--ink)/.6)]">Comédies musicales et concerts hommage</span></h1>
      <div className="mt-10 flex flex-col items-start gap-4">
        <label className="flex w-full max-w-[520px] flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.60)]">Ville ou spectacle
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Toulouse, Flashdance…" className="h-14 border-b border-[rgb(var(--ink))] bg-transparent text-[24px] text-[rgb(var(--ink))] placeholder:text-[rgb(var(--ink)/.30)] focus:outline-none" />
        </label>
        <p className="text-[15px] text-[rgb(var(--ink)/.60)]">{liste.length} représentation{liste.length > 1 ? 's' : ''}</p>
      </div>
    </section>
    </div>
    <section className="mx-auto max-w-[1440px] px-6 pb-32 md:px-12">
      <div ref={box} className="pointer-events-none fixed left-0 top-0 z-30 hidden w-[140px] md:block" aria-hidden="true">
        {vu && <Pixel key={vu} src={aff(vu)} className="aspect-[2/3] w-full" />}
      </div>
      <ul onPointerLeave={() => setVu(null)}>
        {liste.map((d) => {
          const m = fmt(d.iso, { month: 'long', year: 'numeric' }); const tete = m !== mois; mois = m
          return (
            <li key={d.id + d.iso + d.h + d.ville}>
              {tete && <p className="mt-14 text-[15px] capitalize text-[rgb(var(--ink)/.50)]">{m}</p>}
              <A to={{ p: 'spectacle', id: d.id, ville: d.ville }} onPointerEnter={() => setVu(d.id)} onFocus={() => setVu(d.id)} 
                className="group grid w-full grid-cols-[72px_minmax(0,1fr)] items-baseline gap-x-6 py-4 text-left md:grid-cols-[110px_minmax(0,1.2fr)_minmax(0,1fr)_auto]">
                <span className="text-[28px] font-[650] tabular-nums tracking-[-0.03em] md:text-[34px]">{fmt(d.iso, { day: '2-digit' })}<span className="ml-2 text-[15px] font-normal text-[rgb(var(--ink)/.50)]">{fmt(d.iso, { weekday: 'short' })}</span></span>
                <span className="text-[24px] font-[650] tracking-[-0.03em] transition-transform duration-500 group-hover:translate-x-3 md:text-[34px]">{d.ville}</span>
                <span className="col-start-2 text-[16px] text-[rgb(var(--ink)/.60)] md:col-start-auto">{NOM[d.id]}{d.salle ? `, ${d.salle}` : ''}{d.h ? `, ${d.h}` : ''}</span>
                <span className="col-start-2 text-[15px] font-semibold opacity-60 transition-opacity group-hover:opacity-100 md:col-start-auto">Réserver</span>
              </A>
            </li>
          )
        })}
      </ul>
      {!liste.length && <p className="mt-12 text-[22px]">Rien pour « {q} » pour l'instant.</p>}
    </section>
    </>
  )
}

/* prévenir un(e) ami(e) : sur téléphone, le menu de partage du téléphone (WhatsApp, Messenger, Instagram, SMS) ; sinon, les liens directs */
function Partage({ titre, texte, lien }: { titre: string; texte: string; lien: string }) {
  const [ouvert, setOuvert] = useState(false)
  const [copie, setCopie] = useState(false)
  const t = encodeURIComponent(texte), u = encodeURIComponent(lien)
  const clic = async () => {
    if (navigator.share) { try { await navigator.share({ title: titre, text: texte }); return } catch (e) { if ((e as Error).name === 'AbortError') return } }
    setOuvert((x) => !x)
  }
  return (
    <span className="inline-flex flex-wrap items-baseline gap-x-5 gap-y-2">
      <button onClick={clic} aria-expanded={ouvert} className="underline underline-offset-4 hover:text-[rgb(var(--ink))]">Prévenir un(e) ami(e)</button>
      {ouvert && <>
        <a href={`https://wa.me/?text=${t}`} target="_blank" rel="noopener" className="apparait text-[rgb(var(--ink)/.70)] hover:text-[rgb(var(--ink))]">WhatsApp</a>
        <a href={`fb-messenger://share/?link=${u}`} className="apparait text-[rgb(var(--ink)/.70)] hover:text-[rgb(var(--ink))]">Messenger</a>
        <a href={`https://www.facebook.com/sharer/sharer.php?u=${u}`} target="_blank" rel="noopener" className="text-[rgb(var(--ink)/.70)] hover:text-[rgb(var(--ink))]">Facebook</a>
        <button onClick={async () => { try { await navigator.clipboard.writeText(texte); setCopie(true) } catch { setCopie(false) } }} className="text-[rgb(var(--ink)/.70)] hover:text-[rgb(var(--ink))]">{copie ? 'Message copié, collez-le sur Instagram' : 'Copier pour Instagram'}</button>
      </>}
    </span>
  )
}

/* plan de la salle, comme sur sarahprod.com : la carte Google n'est chargée qu'à la demande */
function Plan({ q }: { q: string }) {
  const [ouvert, setOuvert] = useState(false)
  const [carte, setCarte] = useState(false)
  useEffect(() => { setOuvert(false); setCarte(false) }, [q])
  const u = encodeURIComponent(q)
  return (
    <>
      <button onClick={() => setOuvert((x) => !x)} aria-expanded={ouvert} className="inline-flex items-center gap-1.5 underline underline-offset-4">
        <svg viewBox="0 0 24 24" className="h-4 w-4 fill-current" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" /></svg>Plan de la salle
      </button>
      {ouvert && (
        <div className="apparait basis-full">
          <div className="mt-2 aspect-[16/9] w-full max-w-[640px] overflow-hidden bg-[rgb(var(--ink)/.08)]">
            {carte ? <iframe title={`Plan : ${q}`} src={`https://maps.google.com/maps?q=${u}&z=15&output=embed`} loading="lazy" referrerPolicy="no-referrer-when-downgrade" className="h-full w-full border-0" />
              : <div className="flex h-full flex-col items-start justify-end gap-3 p-5"><p className="max-w-[44ch] text-[15px] text-[rgb(var(--ink)/.75)]">La carte est fournie par Google, qui dépose des cookies.</p><button onClick={() => setCarte(true)} className="appui border border-[rgb(var(--ink))] px-4 py-2.5 text-[15px] font-semibold">Afficher la carte</button></div>}
          </div>
          <div className="mt-3 flex flex-wrap gap-x-6 gap-y-2">
            <a href={`https://www.google.com/maps/search/?api=1&query=${u}`} target="_blank" rel="noopener" className="underline underline-offset-4">Ouvrir dans Google Maps</a>
            <a href={`https://www.google.com/maps/dir/?api=1&destination=${u}`} target="_blank" rel="noopener" className="underline underline-offset-4">Itinéraire</a>
          </div>
        </div>
      )}
    </>
  )
}

function ics(s: Show, d: D) {
  const j = d.iso.replace(/-/g, '')
  const m = /^(\d{1,2})h(\d{2})?$/.exec(d.h || '')
  const quand = m ? `DTSTART;TZID=Europe/Paris:${j}T${m[1].padStart(2, '0')}${m[2] || '00'}00` : `DTSTART;VALUE=DATE:${j}`
  const txt = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sarah Prod//FR', 'BEGIN:VEVENT', `UID:${s.id}-${j}-${sans(d.ville)}@sarahprod.com`, `DTSTAMP:${j}T000000Z`, quand, `SUMMARY:${s.titre}`, `LOCATION:${d.salle ? d.salle + ', ' : ''}${d.ville}`, `URL:${d.lien}`, 'END:VEVENT', 'END:VCALENDAR'].join('\r\n')
  return URL.createObjectURL(new Blob([txt], { type: 'text/calendar' }))
}

/* la scène : le teaser joue dans le cadre d'un théâtre, le rideau s'ouvre au défilement */
function Scene({ id }: { id: string }) {
  const r = useRef<HTMLElement>(null)
  const v = useRef<HTMLVideoElement>(null)
  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      const tl = gsap.timeline(tel() ? { paused: true, defaults: { duration: 1.8, ease: 'power3.inOut' } } : { scrollTrigger: { trigger: '.cadre', start: 'top 80%', end: 'top 20%', scrub: 0.6 } })
      if (tel()) vu(r.current!.querySelector('.cadre'), () => tl.play(), 0.35)
      tl.to('.rd-g', { xPercent: -100, ease: 'none' }, 0).to('.rd-d', { xPercent: 100, ease: 'none' }, 0)
        .fromTo('.rampe', { opacity: 0 }, { opacity: 1, ease: 'none' }, 0)
        .fromTo('.sc-v', { scale: 1.08, filter: 'brightness(.35)' }, { scale: 1, filter: 'brightness(1)', ease: 'none' }, 0)
    })
    mm.add('(prefers-reduced-motion: reduce)', () => { gsap.set(['.rd-g', '.rd-d'], { autoAlpha: 0 }) })
    const io = new IntersectionObserver(([e]) => { const el = v.current; if (!el || calme()) return; if (e.isIntersecting) el.play().catch(() => {}); else el.pause() }, { threshold: 0.4 })
    if (v.current) io.observe(v.current)
    return () => { io.disconnect(); mm.revert() }
  }, { scope: r })
  const pli = { backgroundImage: 'repeating-linear-gradient(90deg,#0d0d0d 0,#2a2a2a 13px,#141414 22px,#0d0d0d 30px)' }
  return (
    <section ref={r} className="bg-[rgb(var(--bg))] py-24 md:py-32">
      <div className="mx-auto max-w-[1440px] px-6 md:px-12">
        <h2 className={H2}>{NOM[id]} en vidéo</h2>
        <div className="cadre relative mx-auto mt-12 max-w-[1100px]">
          <div className="h-5 md:h-9" style={pli} aria-hidden="true" />
          <div className="relative aspect-video overflow-hidden bg-black">
            <video ref={v} className="sc-v h-full w-full object-contain" src={`/n/vid/${VID[id]}-teaser.mp4`} poster={aff(id)} muted loop playsInline preload="metadata" controls={calme()} aria-label={`Extrait de ${s_titre(id)}`} />
            <div className="rd-g absolute inset-y-0 left-0 w-1/2" style={pli} aria-hidden="true" />
            <div className="rd-d absolute inset-y-0 right-0 w-1/2" style={pli} aria-hidden="true" />
          </div>
          <div className="rampe mx-auto h-[2px] w-[92%] bg-[rgb(var(--ink))] shadow-[0_0_24px_6px_rgba(237,237,233,.35)]" aria-hidden="true" />
          <svg viewBox="0 0 1000 120" className="mt-2 w-full" aria-hidden="true">
            {[0, 1, 2].map((rg) => Array.from({ length: 14 + rg * 2 }).map((_, i, a) => {
              const w = 1000 / a.length, cx = i * w + w / 2, y = 10 + rg * 36 + Math.pow((cx - 500) / 500, 2) * 18
              return <path key={`${rg}-${i}`} d={`M${cx - w / 2 + 5} ${y + 34} v-22 a${w / 2 - 5} 14 0 0 1 ${w - 10} 0 v22 z`} style={{ fill: `rgb(var(--ink) / ${[0.1, 0.075, 0.05][rg]})` }} />
            }))}
          </svg>
        </div>
      </div>
    </section>
  )
}
const s_titre = (id: string) => SHOWS.find((x) => x.id === id)?.titre || ''

function Spectacle({ id, ville, go }: { id: string; ville?: string; go: (p: Page) => void }) {
  const s = SHOWS.find((x) => x.id === id)!
  const root = useRef<HTMLDivElement>(null)
  const rail = useRef<HTMLDivElement>(null)
  const pxEl = useRef<HTMLSpanElement>(null)
  const prixAvant = useRef<number | null>(null)
  const debut = Math.max(0, s.dates.findIndex((d) => ville && memeVille(d.ville, ville)))
  const [sel, setSel] = useState(debut)
  const d = s.dates[sel]
  const p = d ? prix(id, d) : null
  const bw = boutique(id, d)
  const [shop, setShop] = useState(false)
  const lien = bw || d?.lien || ''
  const ouvrir = (e: React.MouseEvent) => { if (!bw) return; e.preventDefault(); setShop(true) }
  const mois = useMemo(() => [...new Set(s.dates.map((x) => x.iso.slice(0, 7)))], [s])
  const [cal, setCal] = useState('')
  useEffect(() => { if (!d) return; const u = ics(s, d); setCal(u); return () => URL.revokeObjectURL(u) }, [s, d])
  const aussi = d ? SHOWS.filter((x) => x.id !== id && x.dates.some((y) => y.ville === d.ville)) : []

  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      gsap.fromTo('.s-aff', { filter: 'grayscale(1) brightness(.45)', scale: 0.94 }, { filter: 'grayscale(0) brightness(1)', scale: 1, duration: 1.8, delay: attente(), ease: 'power2.out' })
      const t = SplitText.create('.s-h1', { type: 'lines', mask: 'lines' })
      gsap.from(t.lines, { yPercent: 105, stagger: 0.08, duration: 1.1, delay: attente(0.15), ease: 'expo.out' })
      gsap.from('.puce', { x: 40, autoAlpha: 0, stagger: 0.03, duration: 0.8, delay: attente(0.3), ease: 'expo.out', clearProps: 'transform,opacity,visibility', onComplete() { this.targets().forEach((t: HTMLElement) => { t.dataset.pret = '1' }) } })
      const tc = gsap.from('.t-card', { y: 50, autoAlpha: 0, stagger: 0.07, duration: 0.9, ease: 'expo.out', paused: true })
      vu(root.current!.querySelector('.troupe'), () => tc.play(), 0.1)
    })
    return () => mm.revert()
  }, { scope: root })

  /* la date choisie : la puce se centre, le prix compte jusqu'à sa valeur */
  useEffect(() => {
    rail.current?.querySelector<HTMLElement>(`[data-i="${sel}"]`)?.scrollIntoView({ inline: 'center', block: 'nearest', behavior: calme() ? 'auto' : 'smooth' })
    if (!p || !pxEl.current) return
    if (calme()) { pxEl.current.textContent = euros(p.n); return }
    /* le prix ne compte qu'à l'arrivée sur la page, ou quand il change vraiment d'une date à l'autre */
    const depart = prixAvant.current
    prixAvant.current = p.n
    const premiere = depart === null
    let tw: gsap.core.Tween | null = null
    if (depart !== p.n) {
      const o = { v: premiere ? 0 : depart! }
      pxEl.current.textContent = euros(o.v)
      tw = gsap.to(o, { v: p.n, duration: premiere ? 0.8 : 0.35, delay: premiere ? attente(0.45) : 0, ease: 'power3.out', onUpdate: () => { if (pxEl.current) pxEl.current.textContent = euros(o.v === p.n ? p.n : Math.round(o.v)) } })
    }
    /* changer de date : petit fondu avec un léger flou, rapide, puisqu'on peut le faire dix fois de suite */
    if (!premiere) gsap.fromTo('.choix > *', { y: 6, autoAlpha: 0, filter: 'blur(2px)' }, { y: 0, autoAlpha: 1, filter: 'blur(0px)', stagger: 0.025, duration: 0.24, ease: 'power3.out', overwrite: true })
    return () => { tw?.kill() }
  }, [sel]) // eslint-disable-line react-hooks/exhaustive-deps

  const allerMois = (m: string) => { const i = s.dates.findIndex((x) => x.iso.startsWith(m)); rail.current?.querySelector<HTMLElement>(`[data-i="${i}"]`)?.scrollIntoView({ inline: 'start', block: 'nearest', behavior: calme() ? 'auto' : 'smooth' }) }
  const msg = d ? encodeURIComponent(`${s.titre}, ${longue(d.iso)}${d.h ? ' à ' + d.h : ''}, ${d.ville}${d.salle ? ', ' + d.salle : ''}.${p ? ' Places ' + pxTxt(p) + ' hors frais.' : ''} On y va ? ${d.lien}`) : ''
  const fiche = s.fiche.filter(([k]) => !/genre/i.test(k))
  const petit = !!ville && s.dates.length > 0

  return (
    <div ref={root} className="pb-24 md:pb-0">
      <section style={scene(id)} className="relative overflow-hidden bg-[rgb(var(--bg))] text-[rgb(var(--ink))]">
        <div className="relative mx-auto grid max-w-[1440px] grid-cols-1 items-center gap-8 px-6 pb-14 pt-24 md:min-h-[100svh] md:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] md:gap-14 md:px-12 md:pt-28">
          <img src={aff(id)} alt={`Affiche ${s.titre}`} className={`s-aff mx-auto w-auto object-contain shadow-[0_30px_90px_rgba(0,0,0,.65)] ${petit ? 'h-[34svh]' : 'h-[50svh]'} md:h-[min(78svh,820px)]`} />
          <div className="min-w-0">
            <p className="text-[15px] text-[rgb(var(--ink)/.65)]">{s.genre}{s.dates.length ? `, ${s.dates.length} dates` : ', bientôt à l\u2019affiche'}</p>
            <h1 className="s-h1 mt-2 text-[clamp(34px,4vw,64px)] font-[650] leading-[.95] tracking-[-0.04em]">{s.titre}</h1>

            {s.dates.length > 0 ? <>
              <div className="mt-8 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-2">
                <h2 className="text-[15px] font-normal text-[rgb(var(--ink)/.65)]">Dates et billets {NOM[id]} {[...new Set(s.dates.map((x) => x.iso.slice(0, 4)))].join('-')}</h2>
                <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1 text-[15px]">{mois.map((m, j) => <span key={m} className="flex items-baseline gap-x-4">{(j === 0 || mois[j - 1].slice(0, 4) !== m.slice(0, 4)) && <span className="text-[18px] font-[650] text-[rgb(var(--ink))]">{m.slice(0, 4)}</span>}{mois.length > 1 && <button onClick={() => allerMois(m)} className="text-[rgb(var(--ink)/.70)] underline-offset-4 hover:text-[rgb(var(--ink))] hover:underline">{fmt(m + '-15', { month: 'short' })}</button>}</span>)}</div>
              </div>
              <div ref={rail} id="dates" className="rail -mx-6 mt-4 flex snap-x snap-mandatory gap-2 overflow-x-auto px-6 pb-3 md:mx-0 md:px-0" role="listbox" aria-label="Dates">
                {s.dates.map((x, i) => {
                  const px = prix(id, x), on = i === sel
                  return (
                    <button key={x.iso + x.ville + i} data-i={i} role="option" aria-selected={on} onClick={() => setSel(i)}
                      className={`puce min-w-[104px] shrink-0 snap-start border px-3.5 py-3 text-left ${on ? 'border-[rgb(var(--acc))] bg-[rgb(var(--acc))] text-[rgb(var(--bg))]' : 'border-[rgb(var(--ink)/.20)] text-[rgb(var(--ink))] hover:border-[rgb(var(--ink)/.60)]'}`}>
                      <span className="block text-[13px] opacity-60">{fmt(x.iso, { weekday: 'short' })}</span>
                      <span className="block text-[30px] font-[650] leading-none tracking-[-0.04em]">{fmt(x.iso, { day: 'numeric' })}</span>
                      <span className="block text-[13px] opacity-60">{fmt(x.iso, { month: 'short' })}</span>
                      <span className="mt-2 block max-w-[110px] truncate text-[15px] font-semibold">{x.ville}</span>
                      <span className="block text-[14px] opacity-75">{px ? pxTxt(px) : 'voir billetterie'}</span>
                    </button>
                  )
                })}
              </div>

              {d && <div className="choix mt-8">
                <h2>
                  <span className="block text-[15px] font-normal text-[rgb(var(--ink)/.65)]">{NOM[id]} à</span>{' '}
                  <span className="mt-2 block text-[clamp(44px,5.6vw,92px)] font-[650] leading-[1] tracking-[-0.045em]">{d.ville}</span><span className="sr-only">, </span>
                  <span className="mt-3 block text-[clamp(19px,1.6vw,24px)] font-semibold first-letter:uppercase">{longue(d.iso)}{d.h ? `, ${d.h}` : ''}</span>
                </h2>
                {d.salle && <p className="mt-1 text-[18px] text-[rgb(var(--ink)/.75)]">{d.salle}</p>}
                <div className="mt-6 flex flex-wrap items-end gap-x-8 gap-y-5">
                  <p className="cpt"><span className="text-[15px] text-[rgb(var(--ink)/.60)]">Lever de rideau</span><br /><span className="text-[56px] font-[650] leading-none tracking-[-0.05em]">{jours(d.iso) > 1 ? <>{jours(d.iso)}<span className="ml-1 text-[24px] tracking-[-0.02em]">jours</span></> : jMoins(d.iso)}</span><br /><span className="text-[14px] text-[rgb(var(--ink)/.60)]">avant {d.ville}</span></p>
                  {p ? <p><span className="text-[15px] text-[rgb(var(--ink)/.60)]">{p.des ? 'Places dès' : 'Place'}</span><br /><span className="text-[56px] font-[650] leading-none tracking-[-0.05em] text-[rgb(var(--acc))]"><span ref={pxEl}>{euros(p.n)}</span> €</span><br /><span className="text-[14px] text-[rgb(var(--ink)/.60)]">hors frais{p.note ? `, ${p.note}` : ''}</span></p>
                    : <p className="max-w-[24ch] text-[16px] text-[rgb(var(--ink)/.70)]">Le prix de cette date est affiché sur la billetterie.</p>}
                  {lien ? <a href={lien} onClick={ouvrir} target="_blank" rel="noopener" data-ville={d.ville} data-s={id} className={BTN}>{bw ? 'Réserver ma place' : `Acheter sur ${vendeur(lien)}`}</a> : <p className="text-[16px]">La billetterie de cette date ouvre bientôt.</p>}
                </div>
                {d.lien && !bw && !d.exact && <p className="mt-3 text-[14px] text-[rgb(var(--ink)/.55)]">Sur la billetterie, choisissez {d.ville}.</p>}
                <div className="mt-6 flex flex-wrap gap-x-6 gap-y-2 text-[15px]">
                  {d.lien && <Partage titre={s.titre} texte={decodeURIComponent(msg)} lien={d.lien} />}
                  <Plan q={`${d.salle ? d.salle + ', ' : ''}${d.ville}`} />
                  {cal && <a href={cal} download={`${id}-${d.iso}.ics`} className="underline underline-offset-4 hover:text-[rgb(var(--ink))]">Ajouter à mon agenda</a>}
                </div>
                {aussi.length > 0 && <p className="mt-6 text-[15px] text-[rgb(var(--ink)/.60)]">Aussi à {d.ville} : {aussi.map((x, k) => <span key={x.id}>{k ? ', ' : ''}<A to={{ p: 'spectacle', id: x.id, ville: d.ville }} className="text-[rgb(var(--ink))] underline underline-offset-4">{NOM[x.id]}</A></span>)}</p>}
              </div>}
            </> : <p className="mt-8 text-[clamp(24px,3vw,40px)] font-[650] tracking-[-0.03em]">Dates bientôt annoncées.</p>}
          </div>
        </div>
      </section>

      {VID[id] && <Scene id={id} />}

      <section className="mx-auto grid max-w-[1440px] grid-cols-1 gap-16 px-6 py-24 md:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] md:px-12 md:py-32">
        <div className="min-w-0">
          <h2 className={H2}>Le spectacle</h2>
          {s.texte.map((t) => <p key={t} className="mt-6 text-[19px] leading-[1.55] text-[rgb(var(--ink)/.80)]">{t}</p>)}
        </div>
        {fiche.length > 0 && (
          <dl className="self-end">
            {fiche.map(([k, v]) => (
              <div key={k} className="grid grid-cols-[minmax(0,1fr)_minmax(0,2fr)] gap-6 py-3 text-[18px]"><dt className="text-[rgb(var(--ink)/.50)]">{k}</dt><dd dangerouslySetInnerHTML={{ __html: v }} /></div>
            ))}
          </dl>
        )}
      </section>

      {id === 'flashdance' && (
        <section className="troupe mx-auto max-w-[1440px] px-6 pb-32 md:px-12">
          <h2 className={H2}>La troupe</h2>
          <div className="mt-12 grid grid-cols-2 gap-6 sm:grid-cols-3 lg:grid-cols-6">
            {[['carla-dona-alex', 'Carla Dona', 'Alex'], ['mickael-alkemia-nick-hurley', 'Mickaël Alkemia', 'Nick Hurley'], ['thierry-sauze-harry', 'Thierry Sauzé', 'Harry'], ['laure-balon-hannah', 'Laure Balon', 'Hannah'], ['daisy-d-alba-louise', "Daisy D'Alba", 'Louise, Miss Wilde'], ['jimmy-bourcereau-frank', 'Jimmy Bourcereau', 'Frank']].map(([f, n, r]) => (
              <figure key={f} className="t-card group"><div className="overflow-hidden"><img src={`/n/img/cast-${f}.jpg`} alt={n} loading="lazy" className="aspect-[4/5] w-full object-cover grayscale transition duration-700 group-hover:scale-[1.03] group-hover:grayscale-0" /></div>
                <figcaption className="mt-4"><span className="block text-[17px] font-semibold">{n}</span><span className="text-[15px] text-[rgb(var(--ink)/.55)]">{r}</span></figcaption></figure>
            ))}
          </div>
        </section>
      )}

      <Galerie id={id} />
      <Faq id={id} titre={s.titre} />
      <Autres id={id} go={go} />

      <section style={scene(id)} className="bg-[rgb(var(--bg))] text-[rgb(var(--ink))]">
        <div className="mx-auto max-w-[1440px] px-6 py-24 md:px-12 md:py-32">
          <h2 className={H2}>{NOM[id]} passe près de chez vous</h2>
          {s.dates.length > 0 && <p className="mt-5 text-[19px] text-[rgb(var(--ink)/.75)]">{s.dates.length} représentation{s.dates.length > 1 ? 's' : ''} {periode(s.dates)}, {s.dates[0].ville === s.dates[s.dates.length - 1].ville ? `à ${s.dates[0].ville}` : `de ${s.dates[0].ville} à ${s.dates[s.dates.length - 1].ville}`}.</p>}
          <div className="mt-8 flex flex-wrap gap-3">
            {s.dates.length > 0 && <button onClick={() => document.getElementById('dates')?.scrollIntoView({ behavior: calme() ? 'auto' : 'smooth', block: 'center' })} className={BTN}>Acheter un billet</button>}
            <A to={{ p: 'alertes' }} className="appui border border-[rgb(var(--ink)/.4)] px-7 py-4 text-[16px] font-semibold hover:border-[rgb(var(--ink))]">Être prévenu des nouvelles dates</A>
          </div>
        </div>
      </section>

      {d && lien && (
        <div style={scene(id)} className="barre-achat fixed inset-x-0 bottom-0 z-40 flex items-center text-[rgb(var(--ink))] justify-between gap-4 border-t border-[rgb(var(--ink)/.15)] bg-[rgb(var(--bg))] px-5 py-3 md:hidden">
          <p className="min-w-0 text-[14px] leading-tight"><span className="block truncate font-semibold">{d.ville}, {courte(d.iso)} <span className="text-[rgb(var(--acc))]">{jMoins(d.iso)}</span></span><span className="text-[rgb(var(--ink)/.60)]">{p ? `${pxTxt(p)} hors frais` : 'prix sur la billetterie'}</span></p>
          <a href={lien} onClick={ouvrir} target="_blank" rel="noopener" data-ville={d.ville} data-s={id} className="appui shrink-0 bg-[rgb(var(--ink))] px-5 py-3 text-[15px] font-semibold text-[rgb(var(--bg))]">Acheter</a>
        </div>
      )}
      {shop && d && bw && <Boutique url={bw} titre={`${NOM[id]} à ${d.ville}`} quand={`${longue(d.iso)}${d.h ? ', ' + d.h : ''}`} style={scene(id)} fermer={() => setShop(false)} />}
    </div>
  )
}

const dateLongue = (iso: string) => fmt(iso, { day: 'numeric', month: 'long', year: 'numeric' })
function Actus({ court }: { court?: boolean }) {
  return (
    <section className={`mx-auto max-w-[1440px] px-6 md:px-12 ${court ? 'pb-32' : 'pb-32 pt-40'}`}>
      {court ? <h2 className={H2}>Actualités</h2> : <h1 className="text-[clamp(52px,8vw,136px)] font-[650] leading-[.9] tracking-[-0.05em]">Actualités<span className="mt-4 block text-[clamp(22px,2.4vw,36px)] font-semibold tracking-[-0.03em] text-[rgb(var(--ink)/.6)]">Coulisses et tournées</span></h1>}
      {!court && <p className="mt-8 max-w-[52ch] text-[19px] leading-[1.55] text-[rgb(var(--ink)/.75)]">Répétitions, retours en tournée, nouvelles villes : ce qui se passe avant le lever de rideau.</p>}
      <div className="mt-12 grid grid-cols-1 gap-12 md:grid-cols-2">
        {ARTICLES.map((a) => (
          <A key={a.slug} to={{ p: 'article', slug: a.slug }} className="reveal group block">
            <div className="overflow-hidden"><img src={a.image} alt="" loading="lazy" className="aspect-[3/2] w-full object-cover grayscale transition duration-700 group-hover:scale-[1.03] group-hover:grayscale-0" /></div>
            <p className="mt-5 text-[15px] text-[rgb(var(--ink)/.55)]">{a.rubrique}, {NOM[a.spectacle]}, {dateLongue(a.date)}</p>
            <p className="mt-2 max-w-[26ch] text-[clamp(26px,2.4vw,36px)] font-[650] leading-[1.05] tracking-[-0.03em] underline-offset-[6px] group-hover:underline">{a.titre}</p>
          </A>
        ))}
      </div>
    </section>
  )
}

/* article : texte repris de l'ancien site (donnees/articles.json), sources en bas */
function Article({ slug }: { slug: string }) {
  const a = ARTICLES.find((x) => x.slug === slug)!
  const s = SHOWS.find((x) => x.id === a.spectacle)
  return (
    <article>
      <header className="mx-auto max-w-[1440px] px-6 pb-12 pt-36 md:px-12 md:pt-40">
        <p className="text-[15px] text-[rgb(var(--ink)/.6)]"><A to={{ p: 'actus' }} className="underline-offset-4 hover:underline">Actualités</A> · {a.rubrique} · <A to={{ p: 'spectacle', id: a.spectacle }} className="underline-offset-4 hover:underline">{s?.titre}</A></p>
        <h1 className="mt-6 max-w-[22ch] text-[clamp(40px,5.6vw,92px)] font-[650] leading-[.95] tracking-[-0.045em]">{a.titre}</h1>
        <p className="mt-8 max-w-[60ch] text-[clamp(19px,1.6vw,23px)] leading-[1.5] text-[rgb(var(--ink)/.8)]">{a.chapo}</p>
        <p className="mt-6 text-[15px] text-[rgb(var(--ink)/.55)]">Publié le <time dateTime={a.date}>{dateLongue(a.date)}</time> par Sarah Prod</p>
      </header>
      <div className="mx-auto max-w-[1440px] px-6 md:px-12"><img src={a.image} alt={a.alt} className="max-h-[78svh] w-full object-cover" /></div>
      <div className="art-corps mx-auto max-w-[760px] px-6 py-16 md:py-24" dangerouslySetInnerHTML={{ __html: a.corps }} />
      {s && (
        <section style={scene(s.id)} className="bg-[rgb(var(--bg))] text-[rgb(var(--ink))]">
          <div className="mx-auto max-w-[1440px] px-6 py-20 md:px-12">
            <h2 className={H2}>Choisissez votre ville</h2>
            {s.dates.length > 0 && <p className="mt-5 text-[19px] text-[rgb(var(--ink)/.75)]">{s.dates.length} représentation{s.dates.length > 1 ? 's' : ''} {periode(s.dates)}.</p>}
            <A to={{ p: 'spectacle', id: s.id }} className={`${BTN} mt-8 inline-block`}>Voir toutes les dates</A>
          </div>
        </section>
      )}
    </article>
  )
}

const HIST: [string, string, string][] = [
  ['violon-sur-le-toit', 'Un violon sur le toit', '2010 – 2011'], ['ali-baba', 'Ali Baba', '2011 – 2012'], ['les-seasons', 'Les Seasons', '2013 – 2014'],
  ['pinocchio', 'Pinocchio', '2014 – 2015'], ['love-me-tender', 'Love Me Tender Le Musical', '2016 – 2017'], ['magicien-doz', "Le Magicien d'Oz", '2018 – 2019'],
  ['vampy', 'Vampy', '2018 – 2019'], ['grease-pdc', 'Grease PDC', ''], ['revanche-blonde', "La Revanche d'une blonde", ''],
]
const FIN = TOUTES.length ? TOUTES[TOUTES.length - 1].iso.slice(0, 4) : ''

function Apropos({ go }: { go: (p: Page) => void }) {
  const root = useRef<HTMLDivElement>(null)
  useGSAP(() => {
    const mm = gsap.matchMedia()
    mm.add('(prefers-reduced-motion: no-preference)', () => {
      gsap.to('.defile', { xPercent: -50, duration: 60, ease: 'none', repeat: -1 })
      const t = SplitText.create('.a-h1', { type: 'lines', mask: 'lines' })
      gsap.from(t.lines, { yPercent: 105, stagger: 0.09, duration: 1.1, delay: attente(0.1), ease: 'expo.out' })
      gsap.from('.a-txt > *', { y: 24, autoAlpha: 0, stagger: 0.08, duration: 0.9, delay: attente(0.45), ease: 'expo.out' })
      const ch = gsap.from('.chiffre b', { textContent: 0, duration: 1.4, ease: 'power2.out', snap: { textContent: 1 }, stagger: 0.1, paused: true })
      vu(root.current!.querySelector('.chiffres'), () => ch.play(), 0.3)
    })
    mm.add('(prefers-reduced-motion: no-preference) and (min-width: 768px)', () => {
      const piste = root.current!.querySelector<HTMLElement>('.piste')!
      gsap.to(piste, { x: () => -(piste.scrollWidth - window.innerWidth + 96), ease: 'none', scrollTrigger: { trigger: '.histo', start: 'top top', end: () => '+=' + (piste.scrollWidth - window.innerWidth), scrub: true, pin: true, invalidateOnRefresh: true } })
    })
    return () => mm.revert()
  }, { scope: root })
  const bande = [...HIST, ...HIST]
  return (
    <div ref={root}>
      <section className="relative overflow-hidden bg-[rgb(var(--bg))]">
        <div className="defile absolute inset-y-0 left-0 flex w-max gap-3 opacity-[.22]" aria-hidden="true">
          {bande.map(([f], i) => <img key={i} src={`/n/img/hist/${f}.jpg`} alt="" className="h-full w-auto object-cover grayscale" />)}
        </div>
        <div className="absolute inset-0 bg-[rgb(var(--bg)/.45)]" />
        <div className="relative mx-auto flex min-h-[92svh] max-w-[1440px] flex-col justify-end px-6 pb-16 pt-32 md:px-12">
          <p className="text-[16px] text-[rgb(var(--ink)/.65)]">Notre histoire</p>
          <h1 className="a-h1 mt-3 max-w-[20ch] text-[clamp(40px,6.4vw,108px)] font-[650] leading-[.92] tracking-[-0.05em]">Sarah Productions, producteur de comédies musicales depuis plus de 15 ans</h1>
          <div className="a-txt mt-10 grid max-w-[1100px] grid-cols-1 gap-6 text-[18px] leading-[1.55] text-[rgb(var(--ink)/.80)] md:grid-cols-2 md:gap-12">
            <p>Sarah Productions produit des spectacles vivants : comédies musicales, concerts hommage et spectacles en famille. Depuis plus de 15 ans, nous créons et faisons tourner nos productions en France et en Belgique.</p>
            <p>De Flashdance à Grease en passant par Dirty Dancing, chaque spectacle mêle chorégraphies, mise en scène et musique live, pour que le public vive le film ou l'album comme s'il y était.</p>
          </div>
        </div>
      </section>

      <section className="chiffres mx-auto grid max-w-[1440px] grid-cols-2 gap-10 px-6 py-20 md:grid-cols-4 md:px-12">
        {[[SHOWS.length, 'spectacles au répertoire'], [TOUTES.length, 'dates à venir'], [NB_VILLES, 'villes'], [FIN, 'tournée annoncée jusqu\u2019en']].map(([n, l]) => (
          <p key={l as string} className="chiffre"><b className="block text-[clamp(56px,6vw,104px)] font-[650] leading-none tracking-[-0.05em]">{n}</b><span className="mt-2 block text-[16px] text-[rgb(var(--ink)/.60)]">{l}</span></p>
        ))}
      </section>

      <Actus court />

      <section className="histo overflow-hidden bg-[rgb(var(--bg))] md:flex md:h-[100svh] md:items-center">
        <div className="w-full">
          <div className="mx-auto max-w-[1440px] px-6 md:px-12">
            <h2 className={H2}>Notre histoire</h2>
            <p className="mt-4 max-w-[46ch] text-[17px] text-[rgb(var(--ink)/.60)]">Les productions qui ont tourné avant les spectacles d'aujourd'hui.</p>
          </div>
          <div className="piste mt-12 flex w-max gap-6 px-6 pb-4 md:px-12">
            {HIST.map(([f, t, a]) => (
              <figure key={f} className="group w-[56vw] shrink-0 md:w-[19vw]">
                <div className="overflow-hidden"><img src={`/n/img/hist/${f}.jpg`} alt={t} loading="lazy" className="aspect-[2/3] w-full object-cover grayscale transition duration-700 group-hover:scale-[1.03] group-hover:grayscale-0" /></div>
                <figcaption className="mt-4"><span className="block text-[15px] text-[rgb(var(--ink)/.55)]">{a || 'Saison passée'}</span><span className="block text-[19px] font-semibold leading-tight">{t}</span></figcaption>
              </figure>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-[rgb(var(--ink))] text-[rgb(var(--bg))]">
        <div className="mx-auto grid max-w-[1440px] grid-cols-1 gap-10 px-6 py-24 md:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] md:px-12">
          <h2 className={H2}>Une question, une salle à remplir ?</h2>
          <div className="space-y-5 text-[19px]">
            <p><span className="block text-[15px] text-[rgb(var(--bg)/.55)]">Email</span><a href="mailto:info@sarahprod.com" className="font-semibold underline-offset-4 hover:underline">info@sarahprod.com</a></p>
            <p><span className="block text-[15px] text-[rgb(var(--bg)/.55)]">Téléphone</span><a href="tel:+33782130742" className="font-semibold underline-offset-4 hover:underline">07 82 13 07 42</a></p>
            <A to={{ p: 'pros' }} className="mt-2 bg-[rgb(var(--bg))] px-7 py-4 text-[16px] font-semibold text-[rgb(var(--ink))]">Espace programmateurs</A>
          </div>
        </div>
      </section>
    </div>
  )
}

/* espace programmateurs : même fonctionnement que l'ancien site (inscription Brevo via /api/inscription, puis accès aux documents) */
function Pros() {
  const [deja, setDeja] = useState<{ prenom: string } | null>(() => { try { return JSON.parse(localStorage.getItem('sp-pro') || 'null') } catch { return null } })
  const [f, setF] = useState({ prenom: '', nom: '', email: '', accord: false, site: '' })
  const [etat, setEtat] = useState<'' | 'envoi' | 'erreur'>('')
  const envoi = async (e: { preventDefault: () => void }) => {
    e.preventDefault(); setEtat('envoi')
    try {
      const r = await fetch('/api/inscription', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ type: 'programmateur', source: 'programmateurs', site: f.site, nom: f.nom.trim(), prenom: f.prenom.trim(), email: f.email.trim() }) })
      if (!r.ok && r.status !== 503) throw new Error()
    } catch { setEtat('erreur'); return }
    try { localStorage.setItem('sp-pro', JSON.stringify({ prenom: f.prenom.trim() })) } catch { /* stockage indisponible */ }
    setDeja({ prenom: f.prenom.trim() }); setEtat('')
  }
  const champ = 'mt-1 h-12 w-full border-b border-[rgb(var(--ink)/.60)] bg-transparent text-[20px] text-[rgb(var(--ink))] focus:border-[rgb(var(--ink))] focus:outline-none'
  return (
    <>
      <section className="mx-auto grid max-w-[1440px] grid-cols-1 gap-16 px-6 pb-24 pt-40 md:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] md:px-12">
        <div>
          <h1 className="text-[clamp(52px,7vw,120px)] font-[650] leading-[.9] tracking-[-0.05em]">Programmer un spectacle dans votre salle.</h1>
          <p className="mt-8 max-w-[46ch] text-[19px] text-[rgb(var(--ink)/.75)]">Comédies musicales, concerts hommage et spectacles en famille : fiches techniques et dossiers de presse pour chaque spectacle.</p>
        </div>
        {deja ? (
          <p className="self-end text-[22px] font-semibold">{deja.prenom ? `Bonjour ${deja.prenom}, voici les documents de chaque spectacle.` : 'Voici les documents de chaque spectacle.'}</p>
        ) : (
          <form onSubmit={envoi} className="self-end">
            <h2 className="text-[22px] font-semibold">Accéder aux documents</h2>
            {([['prenom', 'Prénom', 'given-name'], ['nom', 'Nom', 'family-name'], ['email', 'Email', 'email']] as const).map(([k, l, ac]) => (
              <label key={k} className="mt-6 block text-[15px] text-[rgb(var(--ink)/.60)]">{l} *<input required type={k === 'email' ? 'email' : 'text'} autoComplete={ac} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} className={champ} /></label>
            ))}
            <input tabIndex={-1} autoComplete="off" aria-hidden="true" value={f.site} onChange={(e) => setF({ ...f, site: e.target.value })} className="absolute -left-[9999px] h-px w-px opacity-0" />
            <label className="mt-6 flex items-start gap-3 text-[15px] leading-snug text-[rgb(var(--ink)/.75)]"><input type="checkbox" required checked={f.accord} onChange={(e) => setF({ ...f, accord: e.target.checked })} className="mt-1 h-4 w-4 shrink-0" /><span>J'accepte que Sarah Prod utilise ces informations pour me recontacter au sujet de la programmation de ses spectacles. <A to={{ p: 'confidentialite' }} className="underline underline-offset-4">Confidentialité</A></span></label>
            <button disabled={etat === 'envoi'} className={`mt-10 ${BTN}`}>Voir les spectacles et les documents</button>
            {etat === 'erreur' && <p role="alert" className="mt-4 text-[16px]">L'envoi n'a pas fonctionné. Réessayez ou écrivez à <a href={`mailto:${MAIL}`} className="underline">{MAIL}</a>.</p>}
          </form>
        )}
      </section>
      {deja && (
        <section className="apparait mx-auto max-w-[1440px] px-6 pb-32 md:px-12">
          <h2 className={H2}>Nos spectacles</h2>
          <ul className="mt-10">
            {SHOWS.map((x) => (
              <li key={x.id} id={x.id} className="grid grid-cols-[56px_minmax(0,1fr)] items-center gap-5 border-t border-[rgb(var(--ink)/.12)] py-5 md:grid-cols-[64px_minmax(0,1fr)_auto]">
                <img src={aff(x.id)} alt="" loading="lazy" className="w-full" />
                <div className="min-w-0"><p className="text-[clamp(20px,2vw,26px)] font-semibold leading-tight">{x.titre}</p><p className="text-[15px] text-[rgb(var(--ink)/.6)]">{x.genre} · <A to={{ p: 'spectacle', id: x.id }} className="underline underline-offset-4">Voir la page du spectacle</A></p></div>
                <A to={{ p: 'contact', sujet: `Fiche technique et dossier de presse - ${x.titre}` }} className="appui col-span-2 border border-[rgb(var(--ink)/.4)] px-5 py-3 text-center text-[15px] font-semibold hover:border-[rgb(var(--ink))] md:col-span-1">Demander la fiche technique et le dossier de presse</A>
              </li>
            ))}
          </ul>
          <p className="mt-10 text-[16px] text-[rgb(var(--ink)/.7)]">Une question sur un spectacle ou ses conditions ? <A to={{ p: 'contact', sujet: 'Programmation' }} className="underline underline-offset-4">Contactez-nous</A> ou appelez le <a href="tel:+33782130742" className="underline underline-offset-4">07 82 13 07 42</a>.</p>
        </section>
      )}
    </>
  )
}

/* période lisible : « de janvier à avril 2027 » */
const periode = (ds: D[]) => {
  const a = ds[0].iso, b = ds[ds.length - 1].iso
  const m = (iso: string, an: boolean) => fmt(iso, an ? { month: 'long', year: 'numeric' } : { month: 'long' })
  if (a.slice(0, 7) === b.slice(0, 7)) return `en ${m(a, true)}`
  return `de ${m(a, a.slice(0, 4) !== b.slice(0, 4))} à ${m(b, true)}`
}

/* questions fréquentes : reprises telles quelles du site en ligne (générateur gen_spectacles.py) */
function Faq({ id, titre }: { id: string; titre: string }) {
  const qr = FAQ[id] || []
  if (!qr.length) return null
  return (
    <section className="mx-auto grid max-w-[1440px] grid-cols-1 gap-10 px-6 pb-24 md:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] md:px-12 md:pb-32">
      <div><h2 className={H2}>Questions fréquentes</h2><p className="mt-4 max-w-[34ch] text-[17px] text-[rgb(var(--ink)/.6)]">Ce qu'on nous demande le plus sur {titre}.</p></div>
      <div>
        {qr.map(([q, r], i) => (
          <details key={q} open={i === 0} className="faq group border-b border-[rgb(var(--ink)/.14)]">
            <summary className="flex cursor-pointer list-none items-start justify-between gap-6 py-5 text-[clamp(18px,1.6vw,22px)] font-semibold leading-snug [&::-webkit-details-marker]:hidden">
              {q}<span aria-hidden="true" className="faq-plus mt-1 shrink-0 text-[22px] leading-none">+</span>
            </summary>
            <p className="max-w-[64ch] pb-6 text-[17px] leading-[1.6] text-[rgb(var(--ink)/.78)]">{r}</p>
          </details>
        ))}
      </div>
    </section>
  )
}

/* photos de scène : bande qu'on fait glisser, un clic ouvre la photo en grand */
function Galerie({ id }: { id: string }) {
  const ph = PHOTOS[id] || []
  const [ouv, setOuv] = useState(-1)
  useEffect(() => {
    if (ouv < 0) return
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') setOuv(-1); if (e.key === 'ArrowRight') setOuv((x) => (x + 1) % ph.length); if (e.key === 'ArrowLeft') setOuv((x) => (x - 1 + ph.length) % ph.length) }
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k)
  }, [ouv, ph.length])
  if (!ph.length) return null
  return (
    <section className="pb-24 md:pb-32">
      <div className="mx-auto flex max-w-[1440px] flex-wrap items-end justify-between gap-4 px-6 md:px-12">
        <h2 className={H2}>En images</h2>
        <p className="text-[15px] text-[rgb(var(--ink)/.55)]">{ph.length} photos, faites glisser</p>
      </div>
      <div className="rail mt-10 flex snap-x snap-mandatory gap-3 overflow-x-auto px-6 pb-2 md:px-12">
        {ph.map(([src, alt], i) => (
          <button key={src} onClick={() => setOuv(i)} className="appui-l shrink-0 snap-start overflow-hidden" aria-label={`Agrandir : ${alt}`}>
            <img src={src} alt={alt} loading="lazy" className="h-[46svh] max-h-[460px] w-auto object-cover transition duration-700 hover:scale-[1.02]" />
          </button>
        ))}
      </div>
      {ouv >= 0 && (
        <div role="dialog" aria-modal="true" aria-label={ph[ouv][1]} onClick={() => setOuv(-1)} className="apparait fixed inset-0 z-50 flex flex-col items-center justify-center gap-4 bg-black/90 p-4">
          <img src={ph[ouv][0]} alt={ph[ouv][1]} className="max-h-[80svh] max-w-full object-contain" onClick={(e) => e.stopPropagation()} />
          <p className="text-center text-[15px] text-white/75">{ph[ouv][1]} · {ouv + 1} / {ph.length}</p>
          <div className="flex gap-3" onClick={(e) => e.stopPropagation()}>
            <button onClick={() => setOuv((x) => (x - 1 + ph.length) % ph.length)} className="appui border border-white/40 px-5 py-3 text-white">Précédente</button>
            <button onClick={() => setOuv(-1)} className="appui bg-white px-5 py-3 font-semibold text-black">Fermer</button>
            <button onClick={() => setOuv((x) => (x + 1) % ph.length)} className="appui border border-white/40 px-5 py-3 text-white">Suivante</button>
          </div>
        </div>
      )}
    </section>
  )
}

/* les autres spectacles : petites affiches, ceux qui tournent d'abord */
function Autres({ id, go }: { id: string; go: (p: Page) => void }) {
  const liste = [...EN_TOURNEE, ...BIENTOT].filter((x) => x.id !== id)
  return (
    <section className="mx-auto max-w-[1440px] px-6 pb-24 md:px-12 md:pb-32">
      <h2 className={H2}>Les autres spectacles</h2>
      <div className="rail -mx-6 mt-10 flex gap-5 overflow-x-auto px-6 pb-2 md:mx-0 md:px-0">
        {liste.map((x) => (
          <A to={{ p: 'spectacle', id: x.id }} key={x.id}  className="appui-l group w-[150px] shrink-0 text-left md:w-[170px]">
            <div className="overflow-hidden"><img src={aff(x.id)} alt={`Affiche ${x.titre}`} loading="lazy" className="aspect-[2/3] w-full object-cover transition duration-700 group-hover:scale-[1.03]" /></div>
            <span className="mt-3 block text-[16px] font-semibold leading-tight">{NOM[x.id]}</span>
            <span className="block text-[14px] text-[rgb(var(--ink)/.55)]">{x.dates.length ? `${x.dates.length} dates` : x.genre}</span>
          </A>
        ))}
      </div>
    </section>
  )
}

/* « Une date près de chez vous ? » : même formulaire que le site en ligne (ville + email) */
function Alertes() {
  const [ok, setOk] = useState(false)
  const [err, setErr] = useState(false)
  return (
    <section className="mx-auto max-w-[1440px] px-6 pb-24 pt-40 md:px-12">
      <h1 className="text-[clamp(48px,7vw,120px)] font-[650] leading-[.92] tracking-[-0.05em]">Une date près de chez vous ?</h1>
      <p className="mt-6 max-w-[52ch] text-[19px] leading-[1.55] text-[rgb(var(--ink)/.8)]">Laissez votre ville et votre email. On vous écrit uniquement quand un spectacle passe près de chez vous.</p>
      {ok ? <p className="apparait mt-10 text-[22px] font-semibold" aria-live="polite">C'est noté. Vous recevrez un email dès qu'un spectacle passe près de chez vous.</p> : (
        <form onSubmit={async (e) => {
          e.preventDefault(); const t = e.currentTarget as HTMLFormElement; const v = (n: string) => (t.elements.namedItem(n) as HTMLInputElement).value
          setErr(false)
          try { const r = await fetch('/api/inscription', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ type: 'alerte', email: v('email').trim(), ville: v('ville').trim(), source: 'alertes', site: v('site') }) }); if (!r.ok) throw new Error() } catch { setErr(true); return }
          setOk(true)
        }} className="mt-10 grid max-w-[860px] gap-6 md:grid-cols-[1fr_1fr_auto] md:items-end">
          <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)]">Votre ville<input name="ville" required autoComplete="address-level2" className="border-b-2 border-[rgb(var(--ink))] bg-transparent pb-2 text-[24px] font-semibold text-[rgb(var(--ink))] focus:outline-none" /></label>
          <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)]">Votre email<input name="email" type="email" required autoComplete="email" className="border-b-2 border-[rgb(var(--ink))] bg-transparent pb-2 text-[24px] font-semibold text-[rgb(var(--ink))] focus:outline-none" /></label>
          <input name="site" tabIndex={-1} autoComplete="off" aria-hidden="true" className="absolute -left-[9999px] h-px w-px opacity-0" />
          <button className={BTN}>Me prévenir</button>
        </form>
      )}
      <p className="mt-6 text-[14px] text-[rgb(var(--ink)/.55)]">Un email uniquement quand un spectacle passe près de chez vous. Désinscription en un clic. <A to={{ p: 'confidentialite' }} className="underline underline-offset-4">Confidentialité</A></p>
      {err && <p role="alert" className="mt-4 text-[16px]">L'envoi n'a pas fonctionné. Réessayez ou écrivez à <a href={`mailto:${MAIL}`} className="underline">{MAIL}</a>.</p>}
    </section>
  )
}

const MAIL = 'info@sarahprod.com'
const TITRES: Record<string, string> = { programme: 'Prochaines dates', actus: 'Actualités', pros: 'Programmateurs', apropos: 'Qui sommes-nous', contact: 'Contact', mentions: 'Mentions légales', confidentialite: 'Confidentialité', alertes: 'Une date près de chez vous' }
function Contact({ sujet }: { sujet?: string }) {
  const [f, setF] = useState({ nom: '', email: '', sujet: sujet || '', message: '' })
  const envoi = (e: { preventDefault: () => void }) => {
    e.preventDefault()
    const corps = `${f.message}\n\n${f.nom} (${f.email})`
    location.href = `mailto:${MAIL}?subject=${encodeURIComponent(f.sujet || 'Message depuis sarahprod.com')}&body=${encodeURIComponent(corps)}`
  }
  const champ = 'border-b-2 border-[rgb(var(--ink))] bg-transparent pb-2 text-[20px] text-[rgb(var(--ink))] focus:outline-none'
  return (
    <section className="mx-auto grid max-w-[1440px] grid-cols-1 gap-16 px-6 pb-24 pt-40 md:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] md:px-12">
      <div>
        <h1 className="text-[clamp(52px,8vw,136px)] font-[650] leading-[.9] tracking-[-0.05em]">Contact<span className="mt-4 block text-[clamp(22px,2.4vw,36px)] font-semibold tracking-[-0.03em] text-[rgb(var(--ink)/.6)]">Planifions un événement</span></h1>
        <dl className="mt-12 space-y-5 text-[18px]">
          <div><dt className="text-[15px] text-[rgb(var(--ink)/.55)]">Email</dt><dd><a href={`mailto:${MAIL}`} className="underline underline-offset-4">{MAIL}</a></dd></div>
          <div><dt className="text-[15px] text-[rgb(var(--ink)/.55)]">Téléphone</dt><dd><a href="tel:+33782130742" className="underline underline-offset-4">07 82 13 07 42</a></dd></div>
          <div><dt className="text-[15px] text-[rgb(var(--ink)/.55)]">Adresse</dt><dd>21 bis rue du Simplon<br />75018 Paris</dd></div>
        </dl>
      </div>
      <form onSubmit={envoi} className="grid content-start gap-8 md:grid-cols-2 md:pt-6">
        <h2 className="text-[clamp(28px,3vw,44px)] font-[650] tracking-[-0.04em] md:col-span-2">Envoyez-nous un message</h2>
        <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)]">Nom *<input required autoComplete="name" value={f.nom} onChange={(e) => setF({ ...f, nom: e.target.value })} className={champ} /></label>
        <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)]">Email *<input type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} className={champ} /></label>
        <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)] md:col-span-2">Sujet<input value={f.sujet} onChange={(e) => setF({ ...f, sujet: e.target.value })} className={champ} /></label>
        <label className="flex flex-col gap-2 text-[15px] text-[rgb(var(--ink)/.6)] md:col-span-2">Message *<textarea required rows={5} value={f.message} onChange={(e) => setF({ ...f, message: e.target.value })} className={`${champ} resize-y`} /></label>
        <div className="md:col-span-2"><button className={BTN}>Envoyer le message</button><p className="mt-4 text-[15px] text-[rgb(var(--ink)/.55)]">Vous pouvez aussi nous écrire directement à <a href={`mailto:${MAIL}`} className="underline underline-offset-4">{MAIL}</a>.</p></div>
      </form>
    </section>
  )
}

/* pages légales : textes repris tels quels du site en ligne (mise à jour du 26 octobre 2026) */
function Legal({ titre, blocs }: { titre: string; blocs: [string, React.ReactNode][] }) {
  return (
    <section className="mx-auto max-w-[1440px] px-6 pb-24 pt-40 md:px-12">
      <h1 className="text-[clamp(48px,7vw,112px)] font-[650] leading-[.92] tracking-[-0.05em]">{titre}</h1>
      <p className="mt-4 text-[15px] text-[rgb(var(--ink)/.55)]">Dernière mise à jour : 26 octobre 2026</p>
      <div className="mt-14 max-w-[760px] space-y-12">
        {blocs.map(([h, c]) => <div key={h}><h2 className="text-[clamp(24px,2.4vw,32px)] font-[650] tracking-[-0.03em]">{h}</h2><div className="legal mt-4 space-y-3 text-[17px] leading-[1.65] text-[rgb(var(--ink)/.8)]">{c}</div></div>)}
      </div>
    </section>
  )
}
const lien = (href: string, t: string) => <a href={href} target={href.startsWith('http') ? '_blank' : undefined} rel="noopener" className="underline underline-offset-4">{t}</a>
const MENTIONS: [string, React.ReactNode][] = [
  ['Éditeur du site', <><p>Sarah Productions SAS, société par actions simplifiée au capital de 100 euros<br />Siège social : 21 bis rue du Simplon, 75018 Paris<br />SIRET : 938 761 681 00015<br />N° de TVA intracommunautaire : FR53 938 761 681<br />Licence d'entrepreneur de spectacles vivants : PLATESV-D-2025-008630<br />Email : {lien(`mailto:${MAIL}`, MAIL)}, téléphone : {lien('tel:+33782130742', '07 82 13 07 42')}</p><p>Directeur de la publication : Serge Tapiero</p></>],
  ['Hébergement', <p>Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, États-Unis, {lien('https://vercel.com', 'vercel.com')}</p>],
  ['Billetterie', <p>Les billets sont vendus sur les billetteries officielles de chaque date (Ticketmaster, E.Leclerc Billetterie, France Billet, billetterie de la salle). L'achat d'un billet se fait sur ces plateformes, selon leurs propres conditions générales de vente et politiques de confidentialité.</p>],
  ['Propriété intellectuelle', <p>Les textes, photos, vidéos, logos et visuels présents sur ce site sont la propriété de Sarah Productions ou de leurs auteurs respectifs. Toute reproduction ou réutilisation sans autorisation écrite est interdite. Les titres des spectacles et des œuvres citées appartiennent à leurs ayants droit.</p>],
]
const CONFID: [string, React.ReactNode][] = [
  ['Responsable du traitement', <p>Sarah Productions SAS, 21 bis rue du Simplon, 75018 Paris. Contact : {lien(`mailto:${MAIL}`, MAIL)}.</p>],
  ['Les données que nous collectons', <>
    <div className="overflow-x-auto"><table className="w-full min-w-[560px] text-left text-[16px]"><thead className="text-[rgb(var(--ink)/.55)]"><tr><th className="py-2 pr-4 font-normal">Formulaire</th><th className="py-2 pr-4 font-normal">Données</th><th className="py-2 pr-4 font-normal">Pourquoi</th><th className="py-2 font-normal">Base légale</th></tr></thead>
      <tbody>{[['« Une date près de chez vous ? »', 'Email, ville', 'Vous prévenir quand un spectacle passe près de chez vous', 'Votre consentement'], ['Espace programmateurs', 'Nom, prénom, email', 'Vous donner accès aux fiches techniques et dossiers de presse, et vous recontacter au sujet de la programmation', 'Votre consentement'], ['Contact', 'Nom, email, message', "Répondre à votre message (le formulaire ouvre votre messagerie : rien n'est enregistré sur le site)", 'Votre demande']].map((r) => <tr key={r[0]} className="border-t border-[rgb(var(--ink)/.12)] align-top">{r.map((c, i) => <td key={i} className="py-3 pr-4">{c}</td>)}</tr>)}</tbody></table></div>
    <p>Les données d'achat de billets (identité, paiement) sont collectées par la billetterie officielle de chaque date (Ticketmaster, E.Leclerc Billetterie, France Billet, billetterie de la salle), selon sa propre politique de confidentialité.</p></>],
  ['Combien de temps', <p>Vos données sont conservées 3 ans à partir de votre dernier contact avec nous (inscription, ouverture ou clic dans un email, échange), puis supprimées.</p>],
  ['Qui y a accès', <ul className="list-disc space-y-2 pl-5"><li>Sarah Productions uniquement. Vos données ne sont ni vendues ni louées.</li><li>Brevo (Sendinblue SAS, France), qui stocke les contacts et envoie nos emails, en tant que sous-traitant.</li><li>Vercel Inc. (États-Unis), qui héberge le site et transmet les formulaires. Ce transfert est encadré par le Data Privacy Framework UE–États-Unis.</li></ul>],
  ['Vous désinscrire', <p>Chaque email contient un lien de désinscription en un clic. Vous pouvez aussi nous écrire à {lien(`mailto:${MAIL}`, MAIL)}.</p>],
  ['Vos droits', <p>Vous pouvez accéder à vos données, les corriger, les supprimer, vous opposer à leur utilisation ou en demander la portabilité, en écrivant à {lien(`mailto:${MAIL}`, MAIL)}. Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir la CNIL ({lien('https://www.cnil.fr', 'cnil.fr')}).</p>],
  ['Cookies', <><p>Les cookies de mesure d'audience (Google Analytics) et de publicité (Meta) ne sont déposés qu'avec votre accord, donné dans le bandeau qui s'affiche à votre première visite. Votre choix est gardé 6 mois. Refuser n'empêche pas d'utiliser le site.</p><p>Les vidéos YouTube ne se chargent que lorsque vous cliquez dessus.</p><p>Sous chaque date, le bouton « Plan de la salle » peut afficher une carte Google Maps. Cette carte est fournie par Google, qui dépose ses propres cookies : elle ne s'affiche que si vous avez accepté les cookies, ou si vous demandez à la voir pour cette fois. Le lien « Ouvrir dans Google Maps » vous emmène simplement sur le site de Google. Plus d'informations : {lien('https://policies.google.com/privacy?hl=fr', 'règles de confidentialité de Google')}.</p></>],
]

function Pied({ go }: { go: (p: Page) => void }) {
  return (
    <footer className="border-t border-[rgb(var(--ink)/.10)]">
      <div className="mx-auto flex max-w-[1440px] flex-wrap items-baseline justify-between gap-6 px-6 py-12 text-[15px] text-[rgb(var(--ink)/.55)] md:px-12">
        <span className="text-[rgb(var(--ink))]">Sarah Productions</span>
        <nav aria-label="Pied de page" className="flex flex-wrap gap-x-8 gap-y-0">
          <A to={{ p: 'accueil' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Spectacles</A>
          <A to={{ p: 'programme' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Programme</A>
          <A to={{ p: 'actus' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Actualités</A>
          <A to={{ p: 'apropos' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">À propos</A>
          <A to={{ p: 'pros' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Programmateurs</A>
          <A to={{ p: 'alertes' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Être prévenu des dates</A>
          <A to={{ p: 'contact' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Contact</A>
          <A to={{ p: 'mentions' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Mentions légales</A>
          <A to={{ p: 'confidentialite' }} className="inline-flex min-h-[44px] items-center hover:text-[rgb(var(--ink))]">Confidentialité</A>
        </nav>
      </div>
    </footer>
  )
}

export default function App() {
  const [page, setPage] = useState<Page>(lire)
  const [n, setN] = useState(0)
  const go = (p: Page) => {
    setN((x) => x + 1)
    window.setTimeout(() => { history.pushState(null, '', chemin(p)); setPage(p); window.scrollTo({ top: 0 }) }, calme() ? 0 : 340)
  }
  GO = go
  useEffect(() => {
    // une ancienne ancre (/#dates) devient l'adresse propre de la page
    if (location.hash && ['#dates', '#spectacles', '#alertes', '#historique'].includes(location.hash)) history.replaceState(null, '', chemin(page))
    const retour = () => { setPage(lire()); window.scrollTo({ top: 0 }) }
    window.addEventListener('popstate', retour); return () => window.removeEventListener('popstate', retour)
  }, []) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { const t = page.p === 'spectacle' ? NOM[page.id] : page.p === 'article' ? ARTICLES.find((x) => x.slug === page.slug)?.titre : TITRES[page.p]; document.title = t ? `${t} | Sarah Prod` : 'Sarah Prod : comédies musicales et concerts en tournée' }, [page])
  useEffect(() => { const t = window.setTimeout(() => ScrollTrigger.refresh(), 100); return () => window.clearTimeout(t) }, [page])
  return (
    <div className="min-h-screen bg-[rgb(var(--bg))] text-[rgb(var(--ink))]">
      <Rideau fermer={n} />
      <Nav go={go} page={page} />
      <main key={JSON.stringify(page)}>
        {page.p === 'accueil' && <Accueil go={go} />}
        {page.p === 'spectacle' && <Spectacle id={page.id} ville={page.ville} go={go} />}
        {page.p === 'programme' && <Programme q0={page.q} go={go} />}
        {page.p === 'actus' && <Actus />}
        {page.p === 'article' && <Article slug={page.slug} />}
        {page.p === 'pros' && <Pros />}
        {page.p === 'apropos' && <Apropos go={go} />}
        {page.p === 'contact' && <Contact sujet={page.sujet} />}
        {page.p === 'alertes' && <Alertes />}
        {page.p === 'mentions' && <Legal titre="Mentions légales" blocs={[...MENTIONS, ['Données personnelles', <p>Voir notre <A to={{ p: 'confidentialite' }} className="underline underline-offset-4">politique de confidentialité et de cookies</A>.</p>]]} />}
        {page.p === 'confidentialite' && <Legal titre="Confidentialité" blocs={CONFID} />}
      </main>
      <Pied go={go} />
    </div>
  )
}

/* boutique Billetweb dans le site : plein écran sur téléphone, panneau à droite sur ordinateur */
function Boutique({ url, titre, quand, style, fermer }: { url: string; titre: string; quand: string; style: React.CSSProperties; fermer: () => void }) {
  const btn = useRef<HTMLButtonElement>(null)
  useEffect(() => {
    const avant = document.activeElement as HTMLElement | null
    btn.current?.focus()
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') fermer() }
    document.addEventListener('keydown', k)
    const o = document.body.style.overflow; document.body.style.overflow = 'hidden'
    return () => { document.removeEventListener('keydown', k); document.body.style.overflow = o; avant?.focus() }
  }, [fermer])
  return (
    <div className="fixed inset-0 z-[60] flex justify-end" role="dialog" aria-modal="true" aria-label={`Billetterie ${titre}`}>
      <div className="absolute inset-0 bg-black/70" onClick={fermer} />
      <div style={style} className="relative flex h-full w-full flex-col bg-[rgb(var(--bg))] text-[rgb(var(--ink))] md:max-w-[560px] md:border-l md:border-[rgb(var(--ink)/.15)]">
        <div className="flex items-start justify-between gap-4 border-b border-[rgb(var(--ink)/.15)] px-5 py-4">
          <p className="min-w-0 leading-tight"><span className="block truncate text-[17px] font-semibold">{titre}</span><span className="text-[14px] text-[rgb(var(--ink)/.65)] first-letter:uppercase">{quand}</span></p>
          <button ref={btn} onClick={fermer} className="appui min-h-[44px] shrink-0 border border-[rgb(var(--ink)/.35)] px-4 text-[15px] font-semibold hover:border-[rgb(var(--ink))]">Fermer</button>
        </div>
        <iframe src={url} title={`Billetterie ${titre}`} className="w-full flex-1 bg-white" />
        <p className="px-5 py-2 text-[13px] text-[rgb(var(--ink)/.6)]">Paiement sécurisé par Billetweb. <a href={url} target="_blank" rel="noopener" className="underline underline-offset-4">Ouvrir dans un nouvel onglet</a></p>
      </div>
    </div>
  )
}
