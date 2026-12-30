// Connecteur MCP Billetweb pour Claude (Streamable HTTP, sans état).
// Adresse : https://sarahprod.com/api/mcp/<MCP_CLE>  — la clé secrète de l'adresse est dans la variable Vercel MCP_CLE.
// La clé Billetweb reste côté serveur : variable Vercel BILLETWEB_TOKEN (la chaîne « Basic … » du back-office Billetweb).
// Lecture libre ; les écritures (créer ou modifier des séances, des billets…) ne passent que par l'outil billetweb_ecrire.
const API = 'https://www.billetweb.fr/api';
const env = (n) => { const k = Object.keys(process.env).find((x) => x.toUpperCase() === n); return k ? String(process.env[k]).trim() : '' };
const auth = () => { const t = env('BILLETWEB_TOKEN'); return /^basic /i.test(t) ? t : 'Basic ' + t };

const OUTILS = [
  { name: 'billetweb_evenements', description: "Liste les événements du compte Billetweb de Sarah Prod (id, nom, dates, lieu, état de la vente).", inputSchema: { type: 'object', properties: { passes: { type: 'boolean', description: 'Inclure les événements passés' } } } },
  { name: 'billetweb_seances', description: "Liste les séances (dates) d'un événement, avec leur jauge et les places vendues.", inputSchema: { type: 'object', properties: { evenement: { type: 'string', description: "id de l'événement" } }, required: ['evenement'] } },
  { name: 'billetweb_tarifs', description: "Liste les tarifs (billets) d'un événement : nom, prix, quota.", inputSchema: { type: 'object', properties: { evenement: { type: 'string' } }, required: ['evenement'] } },
  { name: 'billetweb_participants', description: "Liste les participants/commandes d'un événement (pour compter les ventes par séance et par jour).", inputSchema: { type: 'object', properties: { evenement: { type: 'string' }, depuis: { type: 'string', description: 'Date AAAA-MM-JJ : seulement les commandes depuis cette date' } }, required: ['evenement'] } },
  { name: 'billetweb_lire', description: "Lecture libre de l'API Billetweb (GET). chemin = partie après /api, ex. « /events » ou « /event/123/dates ». parametres = paramètres de requête.", inputSchema: { type: 'object', properties: { chemin: { type: 'string' }, parametres: { type: 'object' } }, required: ['chemin'] } },
  { name: 'billetweb_ecrire', description: "Écriture dans l'API Billetweb (POST, PUT ou DELETE) : créer ou modifier des séances, des billets, un événement depuis un modèle. À n'utiliser qu'après accord explicite de Youssef dans la conversation.", inputSchema: { type: 'object', properties: { methode: { type: 'string', enum: ['POST', 'PUT', 'DELETE'] }, chemin: { type: 'string' }, corps: { description: 'Corps JSON envoyé à Billetweb' } }, required: ['methode', 'chemin'] } },
]

async function appel(methode, chemin, parametres, corps) {
  if (!env('BILLETWEB_TOKEN')) throw new Error('Variable BILLETWEB_TOKEN absente dans Vercel.')
  if (!/^\/[A-Za-z0-9_\-/]*$/.test(chemin || '')) throw new Error('Chemin invalide : il doit commencer par / et ne contenir que lettres, chiffres, - et _.')
  const u = new URL(API + chemin)
  u.searchParams.set('version', '1')
  for (const [k, v] of Object.entries(parametres || {})) u.searchParams.set(k, String(v))
  const r = await fetch(u, { method: methode, headers: { Authorization: auth(), Accept: 'application/json', ...(corps !== undefined ? { 'Content-Type': 'application/json' } : {}) }, body: corps !== undefined ? JSON.stringify(corps) : undefined })
  const txt = await r.text()
  if (!r.ok) throw new Error(`Billetweb a répondu ${r.status} : ${txt.slice(0, 800)}`)
  return txt.length > 90000 ? txt.slice(0, 90000) + '\n[… réponse coupée, affiner la requête]' : txt
}

async function outil(nom, a = {}) {
  switch (nom) {
    case 'billetweb_evenements': return appel('GET', '/events', a.passes ? { past: 1 } : {})
    case 'billetweb_seances': return appel('GET', `/event/${encodeURIComponent(a.evenement)}/dates`)
    case 'billetweb_tarifs': return appel('GET', `/event/${encodeURIComponent(a.evenement)}/tickets`)
    case 'billetweb_participants': return appel('GET', `/event/${encodeURIComponent(a.evenement)}/attendees`, a.depuis ? { last_update: Math.floor(new Date(a.depuis + 'T00:00:00Z').getTime() / 1000) } : {})
    case 'billetweb_lire': return appel('GET', a.chemin, a.parametres)
    case 'billetweb_ecrire': return appel(a.methode, a.chemin, null, a.corps)
    default: throw new Error('Outil inconnu : ' + nom)
  }
}

function rep(res, id, result, error) {
  res.setHeader('Content-Type', 'application/json')
  res.status(200).send(JSON.stringify(error ? { jsonrpc: '2.0', id, error } : { jsonrpc: '2.0', id, result }))
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store')
  res.setHeader('X-Robots-Tag', 'noindex')
  const cle = env('MCP_CLE')
  if (!cle || req.query.cle !== cle) return res.status(404).send('Not found')
  if (req.method === 'GET' || req.method === 'DELETE') return res.status(405).send('Method Not Allowed')
  if (req.method !== 'POST') return res.status(405).send('Method Not Allowed')
  let m = req.body
  if (typeof m === 'string') { try { m = JSON.parse(m) } catch { return rep(res, null, null, { code: -32700, message: 'JSON invalide' }) } }
  if (Array.isArray(m)) m = m[0]
  if (!m || !m.method) return res.status(400).send('Bad Request')
  if (m.id === undefined || m.id === null) return res.status(202).end() // notification
  try {
    if (m.method === 'initialize') return rep(res, m.id, { protocolVersion: (m.params && m.params.protocolVersion) || '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'billetweb-sarahprod', version: '1.0.0' }, instructions: "Billetweb de Sarah Prod. Lire librement ; n'écrire (billetweb_ecrire) qu'après accord explicite de Youssef." })
    if (m.method === 'ping') return rep(res, m.id, {})
    if (m.method === 'tools/list') return rep(res, m.id, { tools: OUTILS })
    if (m.method === 'tools/call') {
      try { const t = await outil(m.params.name, m.params.arguments || {}); return rep(res, m.id, { content: [{ type: 'text', text: t }] }) }
      catch (e) { return rep(res, m.id, { content: [{ type: 'text', text: String(e.message || e) }], isError: true }) }
    }
    return rep(res, m.id, null, { code: -32601, message: 'Méthode inconnue : ' + m.method })
  } catch (e) { return rep(res, m.id, null, { code: -32603, message: String(e.message || e) }) }
}
