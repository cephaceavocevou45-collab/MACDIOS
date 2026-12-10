let identifiantsReinitialisation = { uid: "", token: "" };

export function capturerEtNettoyerLienReinitialisation() {
  const url = new URL(window.location.href);
  if (url.pathname.replace(/\/+$/, "") !== "/nouveau-mot-de-passe") return;
  if (!url.searchParams.has("uid") && !url.searchParams.has("token")) return;

  identifiantsReinitialisation = {
    uid: url.searchParams.get("uid") || "",
    token: url.searchParams.get("token") || "",
  };
  url.searchParams.delete("uid");
  url.searchParams.delete("token");

  const recherche = url.searchParams.toString();
  const adresseNettoyee = `${url.pathname}${recherche ? `?${recherche}` : ""}${url.hash}`;
  window.history.replaceState(window.history.state, "", adresseNettoyee);
}

export function lireIdentifiantsReinitialisation() {
  return identifiantsReinitialisation;
}

export function lienReinitialisationDisponible({ uid, token }) {
  return Boolean(uid && token);
}
