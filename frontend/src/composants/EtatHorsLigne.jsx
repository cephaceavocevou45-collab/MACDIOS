import { useCallback, useEffect, useState } from "react";
import { useAuth } from "../contexte/AuthContext";
import { lireVentesEnAttente, supprimerVenteEnAttente, synchroniserVentesEnAttente } from "../utils/horsLigne";

export default function EtatHorsLigne() {
  const { commercant } = useAuth();
  const commercantId = commercant?.id;
  const [enLigne, setEnLigne] = useState(navigator.onLine);
  const [enAttente, setEnAttente] = useState(0);
  const [ventesEnAttente, setVentesEnAttente] = useState([]);
  const [synchronisation, setSynchronisation] = useState(false);

  const actualiser = useCallback(async () => {
    if (!commercantId) return;
    try { const ventes = await lireVentesEnAttente(commercantId); setVentesEnAttente(ventes); setEnAttente(ventes.length); }
    catch { setVentesEnAttente([]); setEnAttente(0); }
  }, [commercantId]);

  const synchroniser = useCallback(async () => {
    if (!commercantId || !navigator.onLine) return;
    setSynchronisation(true);
    try { await synchroniserVentesEnAttente(commercantId); }
    finally { await actualiser(); setSynchronisation(false); }
  }, [actualiser, commercantId]);

  useEffect(() => {
    const enligne = () => { setEnLigne(true); synchroniser(); };
    const horsligne = () => setEnLigne(false);
    const changement = () => actualiser();
    window.addEventListener("online", enligne);
    window.addEventListener("offline", horsligne);
    window.addEventListener("ventes-hors-ligne-change", changement);
    actualiser();
    if (navigator.onLine) synchroniser();
    return () => {
      window.removeEventListener("online", enligne);
      window.removeEventListener("offline", horsligne);
      window.removeEventListener("ventes-hors-ligne-change", changement);
    };
  }, [actualiser, synchroniser]);

  if (enLigne && !enAttente) return null;
  return <div className="alert-box mx-4 mt-3 md:mx-8" role="status">
    <div className="flex flex-wrap items-center justify-between gap-2">
      <span>{enLigne
        ? `${enAttente} vente${enAttente > 1 ? "s" : ""} en attente de synchronisation.`
        : "Hors connexion. Les ventes saisies seront mises en attente sur cet appareil."}</span>
      {enLigne && enAttente > 0 && ventesEnAttente.some((vente) => !vente.erreur) && <button className="font-semibold underline" type="button" onClick={synchroniser} disabled={synchronisation}>
        {synchronisation ? "Synchronisation…" : "Synchroniser maintenant"}
      </button>}
    </div>
    {enLigne && ventesEnAttente.filter((vente) => vente.erreur).map((vente) => <div className="mt-2 flex flex-wrap items-center justify-between gap-2 border-t border-current/15 pt-2" key={vente.id}>
      <span>{vente.erreur} (article {vente.donnees.produit}, quantité {vente.donnees.quantite})</span>
      <button className="font-semibold underline" type="button" onClick={async () => { await supprimerVenteEnAttente(vente.id); await actualiser(); }}>Retirer cette vente</button>
    </div>)}
  </div>;
}
