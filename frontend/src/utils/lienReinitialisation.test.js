import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { afterEach, test } from "node:test";
import {
  capturerEtNettoyerLienReinitialisation,
  lienReinitialisationDisponible,
  lireIdentifiantsReinitialisation,
} from "./lienReinitialisation.js";

const ancienneFenetre = globalThis.window;

afterEach(() => {
  if (ancienneFenetre === undefined) delete globalThis.window;
  else globalThis.window = ancienneFenetre;
});

test("capture uid/token en mémoire et les retire de l’URL en préservant le reste", () => {
  let remplacee;
  globalThis.window = {
    location: { href: "https://macdios.example/nouveau-mot-de-passe?uid=abc&token=secret&lang=fr#form" },
    history: {
      state: { navigation: 1 },
      replaceState(...args) { remplacee = args; },
    },
  };

  capturerEtNettoyerLienReinitialisation();

  assert.deepEqual(lireIdentifiantsReinitialisation(), { uid: "abc", token: "secret" });
  assert.deepEqual(remplacee, [
    { navigation: 1 },
    "",
    "/nouveau-mot-de-passe?lang=fr#form",
  ]);
  assert.doesNotMatch(remplacee[2], /uid|token|secret/);
});

test("ignore les URL sans paramètre de réinitialisation et les autres pages", () => {
  let appels = 0;
  globalThis.window = {
    location: { href: "https://macdios.example/connexion?token=autre-contexte" },
    history: { state: null, replaceState() { appels += 1; } },
  };

  capturerEtNettoyerLienReinitialisation();

  assert.equal(appels, 0);
});

test("an incomplete link is unavailable while a complete link can show the form", () => {
  assert.equal(lienReinitialisationDisponible({ uid: "", token: "" }), false);
  assert.equal(lienReinitialisationDisponible({ uid: "abc", token: "" }), false);
  assert.equal(lienReinitialisationDisponible({ uid: "", token: "secret" }), false);
  assert.equal(lienReinitialisationDisponible({ uid: "abc", token: "secret" }), true);
});

test("after a reload, a fresh module instance has no reset credentials", async () => {
  const moduleRecharge = await import(`./lienReinitialisation.js?reload=${Date.now()}`);
  assert.deepEqual(moduleRecharge.lireIdentifiantsReinitialisation(), { uid: "", token: "" });
  assert.equal(lienReinitialisationDisponible(moduleRecharge.lireIdentifiantsReinitialisation()), false);
});

test("the page immediately explains a missing link, hides the form, and links to a new request", () => {
  const page = readFileSync(new URL("../pages/NouveauMotDePasse.jsx", import.meta.url), "utf8");
  assert.match(page, /!lienDisponible && <div className="alert-box" role="alert">/);
  assert.match(page, /perdu apr&egrave;s le rechargement/);
  assert.match(page, /to="\/mot-de-passe-oublie"/);
  assert.match(page, /: lienDisponible && <form/);
});

test("reset credentials remain memory-only and are posted without returning to the URL", () => {
  const page = readFileSync(new URL("../pages/NouveauMotDePasse.jsx", import.meta.url), "utf8");
  const helper = readFileSync(new URL("./lienReinitialisation.js", import.meta.url), "utf8");
  assert.match(page, /uid, token, nouveau_mot_de_passe/);
  assert.doesNotMatch(`${page}\n${helper}`, /localStorage|sessionStorage/);
  assert.match(helper, /url\.searchParams\.delete\("uid"\)/);
  assert.match(helper, /url\.searchParams\.delete\("token"\)/);
  assert.doesNotMatch(helper, /searchParams\.set\("(?:uid|token)"/);
});
