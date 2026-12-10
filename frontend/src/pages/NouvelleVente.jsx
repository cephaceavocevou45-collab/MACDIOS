import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { api, messageErreur } from "../api";
import Button from "../composants/Button";
import Card from "../composants/Card";
import DicteeVocale from "../composants/DicteeVocale";
import Icon from "../composants/Icon";
import { SkeletonCard } from "../composants/Skeleton";
import { useToast } from "../composants/ToastProvider";
import { extraireListe, formaterFCFA } from "../utils";
import { extraireChampsDictee, lireNombreDicte } from "../utils/dicteeVocale";
import { TexteLocalise, traduire } from "../contexte/LangueContext";
import { useAuth } from "../contexte/AuthContext";
import { ajouterVenteEnAttente, enregistrerCatalogueHorsLigne, lireCatalogueHorsLigne } from "../utils/horsLigne";

export default function NouvelleVente() {
  const [produits,setProduits]=useState([]), [clients,setClients]=useState([]);
  const [produitId,setProduitId]=useState(""), [quantite,setQuantite]=useState(1), [clientId,setClientId]=useState("");
  const [rechercheProduit,setRechercheProduit]=useState(""), [rechercheClient,setRechercheClient]=useState("");
  const [chargement,setChargement]=useState(true), [enregistrement,setEnregistrement]=useState(false), [erreur,setErreur]=useState("");
  const notifier=useToast();
  const { commercant } = useAuth();
  const [enLigne,setEnLigne] = useState(navigator.onLine);
  useEffect(()=>{const enligne=()=>setEnLigne(true), horsligne=()=>setEnLigne(false);window.addEventListener("online",enligne);window.addEventListener("offline",horsligne);return()=>{window.removeEventListener("online",enligne);window.removeEventListener("offline",horsligne);};},[]);
  useEffect(()=>{let actif=true;const charger=async()=>{try{const [p,c]=await Promise.all([api.get("/api/produits/",{params:{page_size:100}}),api.get("/api/clients/",{params:{page_size:100}})]);const catalogue={produits:extraireListe(p.data),clients:extraireListe(c.data)};if(actif){setProduits(catalogue.produits);setClients(catalogue.clients);if(commercant?.id)await enregistrerCatalogueHorsLigne(commercant.id,catalogue.produits,catalogue.clients);}}catch(error){const local=commercant?.id?await lireCatalogueHorsLigne(commercant.id).catch(()=>null):null;if(actif&&local){setProduits(local.produits||[]);setClients(local.clients||[]);setErreur("Catalogue enregistré sur cet appareil. Les quantités affichées peuvent avoir changé depuis la dernière connexion.");}else if(actif){const texte=messageErreur(error);setErreur(texte);notifier(texte,"error");}}finally{if(actif)setChargement(false);}};charger();const connexionRetablie=()=>charger();window.addEventListener("online",connexionRetablie);return()=>{actif=false;window.removeEventListener("online",connexionRetablie);};},[commercant?.id,notifier]);
  const produit=produits.find((p)=>String(p.id)===produitId);
  useEffect(()=>{const match=produits.find((p)=>p.nom.trim().toLocaleLowerCase()===rechercheProduit.trim().toLocaleLowerCase());if(match)setProduitId(String(match.id));},[produits,rechercheProduit]);
  useEffect(()=>{const match=clients.find((c)=>c.nom.trim().toLocaleLowerCase()===rechercheClient.trim().toLocaleLowerCase());if(match)setClientId(String(match.id));},[clients,rechercheClient]);
  const total=useMemo(()=>Number(produit?.prix||0)*Number(quantite||0),[produit,quantite]);
  function dicterVente(phrase,{final=false}={}){
    const champs=extraireChampsDictee(phrase,{
      produit:{aliases:["produit","article","product","producto","produto"]},
      quantite:{aliases:["quantite vendue","quantite","qte","quantity","cantidad","quantidade"],type:"number"},
      client:{aliases:["client","customer","cliente","comprador"]},
    },"produit");
    if(champs.produit)setRechercheProduit(champs.produit);
    if(champs.quantite)setQuantite(lireNombreDicte(champs.quantite));
    if(champs.client)setRechercheClient(champs.client);
    if(final){if(champs.produit)setProduitId("");if(champs.client)setClientId("");}
  }
  async function selectionnerCodeBarres(code) {
    const valeur = code.trim();
    if (!valeur) return;
    try {
      const resultat = enLigne ? extraireListe((await api.get("/api/produits/", { params: { recherche: valeur, page_size: 100 } })).data) : produits;
      if (enLigne) setProduits(resultat);
      const correspondance = resultat.find((item) => item.code_barres?.toLowerCase() === valeur.toLowerCase()) || resultat.find((item)=>item.nom.toLowerCase()===valeur.toLowerCase()) || (resultat.length === 1 ? resultat[0] : null);
      if (!correspondance) { setErreur(traduire("Aucun produit ne correspond à ce code-barres.")); return; }
      if (correspondance.quantite_stock < 1) { setErreur(traduire("Ce produit est en rupture de stock.")); return; }
      setProduitId(String(correspondance.id)); setErreur("");
    } catch (error) { setErreur(messageErreur(error)); }
  }
  async function enregistrer(event){
    event.preventDefault();setErreur("");setEnregistrement(true);
    const produitVendu=Number(produitId),quantiteVendue=Number(quantite);
    const donnees={produit:produitVendu,client:clientId?Number(clientId):null,quantite:quantiteVendue};
    const cle=globalThis.crypto?.randomUUID?.()||`${Date.now()}-${Math.random().toString(36).slice(2)}`;
    try{
      if(!enLigne)throw new Error("hors-ligne");
      await api.post("/api/ventes/",donnees,{headers:{"Idempotency-Key":cle}});
      notifier("Vente enregistrée et stock mis à jour.");
    }catch(error){
      if((!navigator.onLine||!error?.response)&&commercant?.id){
        try{await ajouterVenteEnAttente(commercant.id,donnees,cle);notifier("Vente gardée sur cet appareil. Elle sera synchronisée dès le retour de la connexion.");}
        catch{const texte="Impossible d'enregistrer cette vente hors ligne sur cet appareil.";setErreur(texte);notifier(texte,"error");return;}
      }else{const texte=messageErreur(error);setErreur(texte);notifier(texte,"error");return;}
    }finally{setEnregistrement(false);}
    const nouveauCatalogue=produits.map((item)=>item.id===produitVendu?{...item,quantite_stock:Math.max(0,item.quantite_stock-quantiteVendue)}:item);
    setProduits(nouveauCatalogue);if(commercant?.id)enregistrerCatalogueHorsLigne(commercant.id,nouveauCatalogue,clients).catch(()=>{});
    setProduitId("");setRechercheProduit("");setQuantite(1);setClientId("");
  }
  if(chargement)return <><div className="page-heading"><div><h1>{<TexteLocalise phrase={"Nouvelle vente"} />}</h1><p>{<TexteLocalise phrase={"Enregistrez un achat en quelques instants."} />}</p></div></div><SkeletonCard/></>;
  const disponibles=produits.filter((p)=>p.quantite_stock>0&&(!rechercheProduit||p.nom.toLocaleLowerCase().includes(rechercheProduit.toLocaleLowerCase())||p.code_barres?.includes(rechercheProduit)));
  const clientsVisibles=clients.filter((c)=>!rechercheClient||c.nom.toLocaleLowerCase().includes(rechercheClient.toLocaleLowerCase())||c.telephone?.includes(rechercheClient));
  return <>
    <div className="page-heading"><div><span className="form-eyebrow">{<TexteLocalise phrase={"Encaissement"} />}</span><h1>{<TexteLocalise phrase={"Nouvelle vente"} />}</h1><p>{<TexteLocalise phrase={"Choisissez un produit et indiquez la quantité vendue."} />}</p></div><Link to="/ventes/historique" className="btn-ghost"><Icon name="clock" size={17}/>{<TexteLocalise phrase={"Historique"} />}</Link></div>
    {!enLigne&&<div className="alert-box mb-4" role="status">Hors connexion : vous pouvez préparer des ventes avec le catalogue enregistré. Elles seront vérifiées et synchronisées au retour du réseau.</div>}
    {erreur&&<div className="alert-box mb-4" role="alert">{erreur}</div>}
    {disponibles.length===0?<Card className="empty-state"><span className="empty-icon"><Icon name="cart" size={25}/></span><h3>{<TexteLocalise phrase={"Aucun produit en stock"} />}</h3><p>{<TexteLocalise phrase={"Ajoutez un produit ou mettez à jour les quantités avant d’enregistrer une vente."} />}</p><Link to="/produits" className="btn-primary mt-2">{<TexteLocalise phrase={"Gérer les produits"} />}{' '}<Icon name="arrow" size={16}/></Link></Card>:
      <div className="sale-layout"><Card className="sale-form-card"><form onSubmit={enregistrer} className="sale-form">
        <DicteeVocale onTranscription={dicterVente} aide="Dictez le produit, la quantité et éventuellement le client. Exemple : Riz local, quantité vendue 3, client Awa."/>
        <label className="field-wrap"><span className="field-label">{<TexteLocalise phrase={"Rechercher un produit"} />}</span><input className="field-control" value={rechercheProduit} onChange={(e)=>{setRechercheProduit(e.target.value);setProduitId("");}} onKeyDown={(event)=>{if(event.key==="Enter"){event.preventDefault();selectionnerCodeBarres(rechercheProduit);}}} placeholder={traduire("Nom du produit ou code-barres")}/><span className="field-hint"><TexteLocalise phrase="Un lecteur de codes-barres USB ou Bluetooth peut être utilisé comme un clavier."/></span></label>
        <label className="field-wrap"><span className="field-label">{<TexteLocalise phrase={"Produit vendu"} />}</span><select className="field-control" required value={produitId} onChange={(e)=>setProduitId(e.target.value)}><option value="">{<TexteLocalise phrase={"Sélectionner dans les résultats"} />}</option>{disponibles.map((p)=><option key={p.id} value={p.id}>{p.nom} — {formaterFCFA(p.prix)}</option>)}</select></label>
        {produit&&<div className="sale-product-hint"><span className="product-icon"><Icon name="box" size={19}/></span><span><strong>{produit.nom}</strong><small>{produit.quantite_stock}{' '}{<TexteLocalise phrase={"unités disponibles"} />}</small></span><strong className="ml-auto">{formaterFCFA(produit.prix)}</strong></div>}
        <label className="field-wrap"><span className="field-label">{<TexteLocalise phrase={"Quantité"} />}</span><div className="quantity-control"><button type="button" className="quantity-button" aria-label={traduire("Diminuer")} onClick={()=>setQuantite((n)=>Math.max(1,Number(n)-1))}>−</button><input className="field-control quantity-input" type="number" min="1" max={produit?.quantite_stock||undefined} step="1" required value={quantite} onChange={(e)=>setQuantite(e.target.value)}/><button type="button" className="quantity-button" aria-label={traduire("Augmenter")} disabled={Boolean(produit)&&Number(quantite)>=produit.quantite_stock} onClick={()=>setQuantite((n)=>Number(n)+1)}>+</button></div>{produit&&Number(quantite)>produit.quantite_stock&&<small className="text-red-700">{<TexteLocalise phrase={"Quantité supérieure au stock disponible."} />}</small>}</label>
        <label className="field-wrap"><span className="field-label">{<TexteLocalise phrase={"Rechercher un client"} />}</span><input className="field-control" value={rechercheClient} onChange={(e)=>{setRechercheClient(e.target.value);setClientId("");}} placeholder={traduire("Nom ou téléphone (facultatif)")}/></label>
        <label className="field-wrap"><span className="field-label">{<TexteLocalise phrase={"Associer un client"} />}{' '}<small className="font-normal text-ink-muted">{<TexteLocalise phrase={"(facultatif)"} />}</small></span><select className="field-control" value={clientId} onChange={(e)=>setClientId(e.target.value)}><option value="">{<TexteLocalise phrase={"Vente sans client"} />}</option>{clientsVisibles.map((c)=><option value={c.id} key={c.id}>{c.nom}</option>)}</select></label>
        <div className="sale-total"><span><small>{<TexteLocalise phrase={"Total de la vente"} />}</small><strong>{formaterFCFA(total)}</strong></span><span className="sale-total-icon"><Icon name="wallet" size={22}/></span></div>
        <Button type="submit" className="w-full" disabled={enregistrement||!produit||Number(quantite)>produit?.quantite_stock}>{enregistrement?"Enregistrement…":<><Icon name="check" size={17}/>{<TexteLocalise phrase={"Confirmer la vente"} />}</>}</Button>
      </form></Card><aside className="sale-side-note"><span className="empty-icon"><Icon name="shield" size={22}/></span><h2>{<TexteLocalise phrase={"Stock mis à jour automatiquement"} />}</h2><p>{<TexteLocalise phrase={"Le prix enregistré pour cette vente est celui du produit au moment de l’achat. Le stock diminue dès la confirmation."} />}</p></aside></div>}
  </>;
}
