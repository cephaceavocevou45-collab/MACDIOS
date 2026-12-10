import { api } from "../api";

const BASE = "macdios-hors-ligne-v1";
const NOM_BD = `${BASE}-donnees`;
let ouverture;
let synchronisationEnCours;

function ouvrirBase() {
  if (!("indexedDB" in window)) return Promise.reject(new Error("Stockage local indisponible."));
  if (!ouverture) ouverture = new Promise((resolve, reject) => {
    const requete = indexedDB.open(NOM_BD, 1);
    requete.onupgradeneeded = () => {
      const base = requete.result;
      if (!base.objectStoreNames.contains("catalogues")) base.createObjectStore("catalogues", { keyPath: "cle" });
      if (!base.objectStoreNames.contains("ventes")) {
        const magasin = base.createObjectStore("ventes", { keyPath: "id" });
        magasin.createIndex("commercantId", "commercantId", { unique: false });
      }
    };
    requete.onsuccess = () => resolve(requete.result);
    requete.onerror = () => reject(requete.error);
  });
  return ouverture;
}

function executer(magasin, mode, operation) {
  return ouvrirBase().then((base) => new Promise((resolve, reject) => {
    const transaction = base.transaction(magasin, mode);
    const resultat = operation(transaction.objectStore(magasin));
    transaction.oncomplete = () => resolve(resultat?.result);
    transaction.onerror = () => reject(transaction.error);
    transaction.onabort = () => reject(transaction.error);
  }));
}

export async function lireCatalogueHorsLigne(commercantId) {
  const cle = String(commercantId);
  return executer("catalogues", "readonly", (magasin) => magasin.get(cle));
}

export async function enregistrerCatalogueHorsLigne(commercantId, produits, clients) {
  const cle = String(commercantId);
  await executer("catalogues", "readwrite", (magasin) => magasin.put({ cle, produits, clients, misAJour: Date.now() }));
}

export async function ajouterVenteEnAttente(commercantId, donnees, cle = null) {
  const id = cle || globalThis.crypto?.randomUUID?.() || `${Date.now()}-${Math.random().toString(36).slice(2)}`;
  await executer("ventes", "readwrite", (magasin) => magasin.put({ id, commercantId: String(commercantId), donnees, creeLe: Date.now() }));
  notifierChangement();
  return id;
}

export async function lireVentesEnAttente(commercantId) {
  const base = await ouvrirBase();
  return new Promise((resolve, reject) => {
    const transaction = base.transaction("ventes", "readonly");
    const requete = transaction.objectStore("ventes").index("commercantId").getAll(String(commercantId));
    requete.onsuccess = () => resolve(requete.result.sort((a, b) => a.creeLe - b.creeLe));
    requete.onerror = () => reject(requete.error);
  });
}

function notifierChangement() {
  window.dispatchEvent(new Event("ventes-hors-ligne-change"));
}

export async function synchroniserVentesEnAttente(commercantId) {
  if (!navigator.onLine) return 0;
  if (synchronisationEnCours) return synchronisationEnCours;
  synchronisationEnCours = (async () => {
    let synchronisees = 0;
    for (const vente of await lireVentesEnAttente(commercantId)) {
      if (vente.erreur) continue;
      try {
        await api.post("/api/ventes/", vente.donnees, { headers: { "Idempotency-Key": vente.id } });
        await executer("ventes", "readwrite", (magasin) => magasin.delete(vente.id));
        synchronisees += 1;
      } catch (erreur) {
        if (erreur?.response?.status === 401) break;
        if ([400, 404, 409, 422].includes(erreur?.response?.status)) {
          vente.erreur = "Vente refusée par le serveur. Retirez-la puis saisissez-la à nouveau après vérification du stock.";
          await executer("ventes", "readwrite", (magasin) => magasin.put(vente));
          break;
        }
        // Une coupure arrête la file pour garder l'ordre de transmission des ventes.
        break;
      }
    }
    notifierChangement();
    return synchronisees;
  })().finally(() => { synchronisationEnCours = null; });
  return synchronisationEnCours;
}

export async function supprimerVenteEnAttente(id) {
  await executer("ventes", "readwrite", (magasin) => magasin.delete(id));
  notifierChangement();
}
