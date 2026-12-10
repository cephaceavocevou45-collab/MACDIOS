from pathlib import Path
import re
import unicodedata


OUT = Path(r"D:\exeeller\mes traveaux\gestion-commerçants\output\pdf\Politique_confidentialite_projet_a_valider.pdf")
PAGE_W, PAGE_H = 595, 842
LEFT, RIGHT = 62, 533
WIDTH = RIGHT - LEFT
NAVY = (0.09, 0.20, 0.30)
GREEN = (0.05, 0.46, 0.36)
GOLD = (0.81, 0.58, 0.20)
INK = (0.13, 0.19, 0.25)
MUTED = (0.38, 0.44, 0.51)
PALE = (0.94, 0.97, 0.96)
LINE = (0.84, 0.88, 0.89)


def pdf_literal(value):
    value = unicodedata.normalize("NFC", value)
    accents = {
        "confidentialite": "confidentialité", "donnees": "données", "donnee": "donnée",
        "reference": "référence", "preparation": "préparation", "entree": "entrée",
        "duree": "durée", "benin": "Bénin", "numero": "numéro", "legal": "légal",
        "coordonnees": "coordonnées", "telephone": "téléphone", "securite": "sécurité",
        "evenements": "événements", "regles": "règles", "regle": "règle",
        "necessaire": "nécessaire", "necessaires": "nécessaires", "deja": "déjà",
        "etre": "être", "traitees": "traitées", "traitee": "traitée",
        "interet": "intérêt", "legitime": "légitime", "determiner": "déterminer",
        "determine": "déterminé", "determines": "déterminés", "determination": "détermination",
        "apres": "après", "oeuvre": "œuvre", "liees": "liées", "liee": "liée",
        "identite": "identité", "caractere": "caractère", "categories": "catégories",
        "finalites": "finalités", "activite": "activité", "responsabilite": "responsabilité",
        "formalites": "formalités", "prealables": "préalables", "declaration": "déclaration",
        "concernees": "concernées", "concernee": "concernée", "concerne": "concerné",
        "legale": "légale", "legales": "légales", "legaux": "légaux",
        "aupres": "auprès", "verifier": "vérifier", "verification": "vérification",
        "verifications": "vérifications", "region": "région", "regions": "régions",
        "entite": "entité", "entites": "entités", "ecran": "écran", "ecrans": "écrans",
        "documente": "documenté", "documentee": "documentée", "etendue": "étendue",
        "hebergement": "hébergement", "conformite": "conformité", "regime": "régime",
        "etapes": "étapes", "etape": "étape", "caracteristiques": "caractéristiques",
        "caracteristique": "caractéristique",
        "preciser": "préciser", "precise": "précisé", "propose": "proposé",
        "encadres": "encadrés", "encadrees": "encadrées", "reserve": "réserve",
        "reserves": "réserves", "dictee": "dictée", "reconnaitre": "reconnaître",
        "parametres": "paramètres", "camera": "caméra", "fonctionnalites": "fonctionnalités",
        "employes": "employés", "autorises": "autorisés", "definitifs": "définitifs",
        "denomination": "dénomination", "dediee": "dédiée", "signee": "signée",
        "signe": "signé", "conseille": "conseillé", "actualisees": "actualisées",
        "justifiee": "justifiée", "justifie": "justifié", "prescription": "prescription",
        "prescriptions": "prescriptions", "autorite": "autorité", "telephone": "téléphone",
        "adresse": "adresse", "acces": "accès", "beneficiaires": "bénéficiaires",
        "conservee": "conservée", "delai": "délai", "delais": "délais", "reponses": "réponses",
        "controle": "contrôle", "commercant": "commerçant", "commercants": "commerçants",
        "utilisees": "utilisées", "recus": "reçus", "recu": "reçu", "a confirmer": "à confirmer",
        "verifiees": "vérifiées", "verifies": "vérifiés", "verifie": "vérifié",
        "examine": "examiné", "examines": "examinés", "examinee": "examinée",
        "donnees": "données", "cote": "côté", "cotes": "côtés", "exterieure": "extérieure",
        "exterieur": "extérieur", "responsable": "responsable", "autorite": "autorité",
        "recueilli": "recueilli", "personnalite": "personnalité", "resume": "résumé",
        "densite": "densité", "peremption": "péremption", "acces": "accès", "acceder": "accéder",
        "limite": "limité", "limites": "limites", "securises": "sécurisés", "securisees": "sécurisées",
        "authentification": "authentification", "identifies": "identifiés", "identifiees": "identifiées",
        "personnes": "personnes", "concernant": "concernant", "concernes": "concernés",
        "concernées": "concernées", "modifie": "modifié", "modifiee": "modifiée",
        "donnees": "données", "premier": "premier", "a verifier": "à vérifier",
        "lorsque configure": "lorsque configuré", "conserve": "conservé", "etablis": "établis",
        "etablies": "établies", "etablie": "établie", "etablir": "établir", "a determiner": "à déterminer",
        "a completer": "à compléter", "a confirmer": "à confirmer", "a verifier": "à vérifier",
        "a renseigner": "à renseigner", "a faire valider": "à faire valider",
    }
    for plain, accented in sorted(accents.items(), key=lambda item: -len(item[0])):
        if " " in plain:
            def replace_phrase(match, accented=accented):
                original = match.group(0)
                if original.isupper():
                    return accented.upper()
                return accented.capitalize() if original[:1].isupper() else accented
            value = re.sub(re.escape(plain), replace_phrase, value, flags=re.IGNORECASE)
            continue
        def replace_word(match, accented=accented):
            original = match.group(0)
            if original.isupper():
                return accented.upper()
            return accented.capitalize() if original[:1].isupper() else accented
        value = re.sub(r"\b" + re.escape(plain) + r"\b", replace_word, value, flags=re.IGNORECASE)
    value = value.replace("\u2019", "'").replace("\u2018", "'")
    value = value.replace("\u201c", '"').replace("\u201d", '"')
    value = value.replace("\u2013", "-").replace("\u2014", "-")
    value = value.replace("\u2026", "...").replace("\u2022", "-")
    value = value.replace("\u00a0", " ")
    raw = value.encode("cp1252", errors="replace")
    return "(" + raw.decode("latin-1").replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") + ")"


def text_width_approx(value, size):
    narrow = " il.,:;'!|`"
    wide = "MW@%&QO"
    units = sum(0.27 if c in narrow else 0.82 if c in wide else 0.52 for c in value)
    return units * size


def wrap(value, size, max_width=WIDTH):
    words = re.sub(r"\s+", " ", value.strip()).split(" ")
    lines, line = [], ""
    for word in words:
        trial = word if not line else line + " " + word
        if line and text_width_approx(trial, size) > max_width:
            lines.append(line)
            line = word
        else:
            line = trial
    if line:
        lines.append(line)
    return lines


class Page:
    def __init__(self, number, label):
        self.number = number
        self.label = label
        self.ops = []
        self.y = 770
        self.rect(0, 830, PAGE_W, 12, GREEN)
        self.text(LEFT, 805, "PROJET DE POLITIQUE DE CONFIDENTIALITE", 8, "F2", GREEN)
        self.text(RIGHT, 805, "A FAIRE VALIDER", 8, "F2", GOLD, align="right")
        self.line(LEFT, 792, RIGHT, 792, LINE, 0.7)

    def color(self, c):
        return "%.3f %.3f %.3f" % c

    def text(self, x, y, value, size=10, font="F1", color=INK, align=None):
        if align == "right":
            x -= text_width_approx(value, size)
        self.ops.append(f"BT /{font} {size:.2f} Tf {self.color(color)} rg 1 0 0 1 {x:.2f} {y:.2f} Tm {pdf_literal(value)} Tj ET")

    def line(self, x1, y1, x2, y2, color=LINE, width=0.7):
        self.ops.append(f"{self.color(color)} RG {width:.2f} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S")

    def rect(self, x, y, w, h, color):
        self.ops.append(f"{self.color(color)} rg {x:.2f} {y:.2f} {w:.2f} {h:.2f} re f")

    def paragraph(self, value, size=9.5, leading=14, indent=0, color=INK, font="F1"):
        for ln in wrap(value, size, WIDTH - indent):
            self.text(LEFT + indent, self.y, ln, size, font, color)
            self.y -= leading
        self.y -= 4

    def bullet(self, value, size=9.3, leading=13.2):
        lines = wrap(value, size, WIDTH - 18)
        self.text(LEFT, self.y, "-", size, "F2", GREEN)
        self.text(LEFT + 15, self.y, lines[0], size, "F1", INK)
        self.y -= leading
        for ln in lines[1:]:
            self.text(LEFT + 15, self.y, ln, size, "F1", INK)
            self.y -= leading
        self.y -= 2

    def heading(self, value, level=1):
        if level == 1:
            self.y -= 9
            self.text(LEFT, self.y, value, 15, "F2", NAVY)
            self.y -= 24
        else:
            self.y -= 4
            self.text(LEFT, self.y, value, 10.7, "F2", GREEN)
            self.y -= 16

    def callout(self, title, body, bg=PALE):
        lines = wrap(body, 9.2, WIDTH - 28)
        height = 26 + len(lines) * 13.2 + 12
        y0 = self.y - height + 5
        self.rect(LEFT, y0, WIDTH, height, bg)
        self.rect(LEFT, y0, 4, height, GREEN)
        self.text(LEFT + 14, self.y - 12, title, 9.3, "F2", NAVY)
        yy = self.y - 29
        for ln in lines:
            self.text(LEFT + 14, yy, ln, 9.2, "F1", INK)
            yy -= 13.2
        self.y = y0 - 15

    def footer(self):
        self.line(LEFT, 43, RIGHT, 43, LINE, 0.7)
        self.text(LEFT, 27, "VERSION DE TRAVAIL - date d'approbation a renseigner", 7.5, "F1", MUTED)
        self.text(RIGHT, 27, f"{self.number:02d}  |  {self.label}", 7.5, "F2", MUTED, align="right")


pages = []

# Page 1: cover and document control.
p = Page(1, "Synthese")
p.y = 720
p.text(LEFT, p.y, "POLITIQUE DE", 28, "F2", NAVY); p.y -= 35
p.text(LEFT, p.y, "CONFIDENTIALITE", 28, "F2", NAVY); p.y -= 43
p.text(LEFT, p.y, "Application: [NOUVEAU NOM A CONFIRMER]", 12.2, "F2", GREEN); p.y -= 27
p.line(LEFT, p.y, LEFT + 85, p.y, GOLD, 2); p.y -= 27
p.paragraph("Document prepare par le developpeur de l'application et transmis directement au juriste ou avocat pour examen et validation. Juriste / avocat : veuillez examiner les traitements decrits, verifier les informations et pieces, completer les points ouverts, puis corriger ou annoter le texte selon le droit applicable.", 10.4, 16)
p.callout("TRANSMISSION DU DEVELOPPEUR AU JURISTE", "Apres votre revue, inscrivez vos observations ou conditions, indiquez si vous approuvez la publication ou si des corrections restent necessaires, puis signez la feuille de decision. Le developpeur signera egalement pour confirmer les informations techniques du projet. L'exploitant devra confirmer les informations qui relevent de sa responsabilite avant publication.", (1.00, 0.97, 0.90))
p.heading("Fiche du document")
for label, value in [
    ("Version", "0.1 - projet de revue juridique"),
    ("Date de preparation", "21 novembre 2026"),
    ("Nom de l'application", "A determiner - le nom commercial sera renseigne apres verification"),
    ("Territoire a examiner", "Benin en premier lieu; autres pays a preciser si le service y est propose"),
    ("Date d'entree en vigueur", "A completer apres validation et publication"),
]:
    p.text(LEFT, p.y, label, 8.6, "F2", MUTED); p.y -= 12
    p.paragraph(value, 9.4, 13)
p.callout("A VERIFIER PAR LE JURISTE", "L'APDP du Benin indique que les traitements de donnees personnelles sont encadres par le Livre V du Code du numerique, modifie notamment par la loi n° 2020-35. Veuillez confirmer les textes a jour et determiner les formalites applicables a ces traitements avant leur mise en oeuvre.", (0.94, 0.96, 0.99))
pages.append(p)

# Page 2: controller, scope, data.
p = Page(2, "Donnees et finalites")
p.y = 765
p.heading("1. Qui s'occupe des donnees ?")
p.paragraph("Exploitant du service / responsable du traitement des comptes, de la facturation, du support et de la securite: [DENOMINATION OU NOM LEGAL], [forme juridique et numero d'immatriculation], [adresse complete], Cotonou, Benin. Courriel de contact a verifier: cephacemacevo@gmail.com. Telephone/WhatsApp a verifier: +229 01 57 17 96 83. Ces coordonnees proviennent du code public actuel et doivent etre confirmees par l'exploitant avant publication.")
p.paragraph("Pour les donnees personnelles de leurs propres clients et fournisseurs que les commercants enregistrent, le commercant peut etre le responsable du traitement et l'exploitant de l'application son sous-traitant, dans la mesure ou l'application agit uniquement sur ses instructions. Cette repartition, le contrat de sous-traitance et les responsabilites doivent etre valides par le juriste.")
p.heading("2. Donnees concernees")
for item in [
    "Compte et boutique: adresse email, mot de passe (stocke sous forme de secret d'authentification, jamais a communiquer), nom de boutique, telephone facultatif, adresse/ville et logo de profil si fournis.",
    "Gestion commerciale: produits, codes-barres ou QR saisis/scannes, prix d'achat et de vente, stocks, seuils d'alerte, date de peremption, ventes, dates, dettes, paiements, corrections et notes.",
    "Clients et fournisseurs ajoutes par le commercant: nom, telephone, email, adresse, notes et historique des achats, dettes, paiements ou receptions associes.",
    "Abonnement et assistance: offre, statut et dates d'abonnement, reference de transaction, demandes et preuve image de paiement manuel; les paiements en ligne sont traites avec FedaPay.",
    "Securite et fonctionnement: identifiants de session, dates de connexion, evenements d'audit, adresse IP lorsque collectee, journaux techniques et donnees de diagnostic si Sentry est active.",
    "Preferences et navigateur: langue, densite d'affichage et informations de session necessaires au fonctionnement de l'interface.",
]: p.bullet(item)
p.heading("3. Finalites", 2)
for item in [
    "Creer et administrer les comptes, authentifier les utilisateurs et fournir les fonctions de gestion de boutique.",
    "Calculer stocks, ventes, soldes, dettes, recus, abonnements et indicateurs demandes par l'utilisateur.",
    "Traiter les paiements d'abonnement, envoyer les courriels necessaires et, lorsque configure, les rappels SMS.",
    "Assurer le support, prevenir la fraude et les acces abusifs, maintenir la disponibilite, diagnostiquer les erreurs et respecter les obligations legales applicables.",
]: p.bullet(item)
pages.append(p)

# Page 3: basis, recipients, transfers.
p = Page(3, "Bases et destinataires")
p.y = 765
p.heading("4. Fondements et caractere des donnees")
p.paragraph("Le fondement juridique doit etre attribue a chaque finalite par le responsable du traitement et confirme au regard du droit beninois. Les fondements envisageables a verifier comprennent l'execution du service demande, le respect d'une obligation legale, le consentement lorsqu'il est requis (notamment certaines communications facultatives) et, si la loi le permet, un interet legitime documente. Ne pas traiter une option facultative comme obligatoire sans justification.")
p.paragraph("Les donnees necessaires au compte et au service sont identifiees dans les formulaires. Les donnees facultatives, par exemple le telephone ou le logo de profil, ne devraient pas conditionner l'acces aux fonctions qui n'en ont pas besoin. L'utilisateur doit pouvoir retirer un consentement facultatif sans perdre les fonctions de base, sous reserve des consequences expliquees.")
p.heading("5. Destinataires et prestataires")
p.paragraph("L'acces interne doit etre limite aux personnes habilitees pour l'administration, le support, la securite et la gestion des abonnements. Les sous-administrateurs n'ont que les droits accordes. Les autres commercants ne doivent pas acceder aux donnees d'une boutique.")
for item in [
    "Railway: hebergement des services applicatifs et de la base PostgreSQL, selon le deploiement actuel.",
    "Cloudinary: stockage des logos et des preuves de paiement; en production, les preuves sont configurees comme ressources authentifiees.",
    "FedaPay: traitement des paiements d'abonnement et informations de transaction necessaires.",
    "Brevo: envoi de courriels lorsque l'envoi reel est active.",
    "Vonage: envoi de SMS lorsque l'envoi reel est active.",
    "Sentry: diagnostic d'erreurs uniquement si un DSN est configure; le code prevoit un filtrage de certains champs sensibles, a verifier en production.",
    "Navigateur et service de reconnaissance vocale: la dictee utilise l'API de reconnaissance vocale du navigateur. Le code examine ne montre pas de stockage audio par l'application, mais le traitement peut dependre du navigateur et de son fournisseur; le fournisseur, la destination, la conservation audio et les parametres doivent etre confirmes.",
]: p.bullet(item, size=8.9, leading=12.4)
p.heading("6. Transferts hors du Benin", 2)
p.paragraph("Certains prestataires peuvent traiter des donnees hors du Benin. Leurs entites contractantes, pays d'hebergement, sous-traitants, clauses contractuelles, garanties et formalites APDP ne sont pas etablis par le seul code de l'application. L'exploitant doit verifier chaque contrat et region de donnees, identifier les transferts, determiner les garanties juridiques et informer les personnes avant la mise en service.")
pages.append(p)

# Page 4: retention, rights, technical.
p = Page(4, "Conservation et droits")
p.y = 765
p.heading("7. Duree de conservation")
p.paragraph("Les durees ci-dessous sont a fixer par categorie par l'exploitant et son juriste. Elles ne doivent pas etre inventees: tenir compte des finalites, des obligations comptables/fiscales, des prescriptions, des demandes de suppression, des sauvegardes et des delais de purge chez les prestataires.")
for item in [
    "Compte et profil commerçant: [duree pendant le compte actif + delai de suppression apres fermeture].",
    "Donnees des clients/fournisseurs, ventes, dettes, paiements et pieces: [duree operationnelle et delai legal de conservation a verifier].",
    "Preuves de paiement et dossiers d'abonnement: [duree de traitement des litiges et obligations comptables a confirmer].",
    "Journaux de securite et adresses IP: [duree minimale et maximale justifiee].",
    "Sauvegardes, replicas et copies chez les sous-traitants: [cycle de retention et delai d'effacement].",
]: p.bullet(item)
p.paragraph("L'archivage d'un client ou produit n'equivaut pas a son effacement: le code preserve des liens historiques. Le parcours de suppression/export du compte et ses effets sur les donnees liees doivent etre expliques clairement et valides.")
p.heading("8. Droits et demandes")
p.paragraph("Sous reserve des conditions et limites prevues par le droit applicable, une personne peut demander l'acces aux donnees la concernant, leur rectification, l'opposition au traitement, l'effacement lorsque celui-ci est applicable, et l'exercice des autres droits reconnus par la legislation. Les fonctions du service prevoient l'export de certaines donnees et une demande de suppression du compte. Les demandes doivent etre adressees a [ADRESSE DE CONFIDENTIALITE A CONFIRMER] et traitees dans les delais legaux, avec verification proportionnee de l'identite.")
p.paragraph("Une personne dont les donnees ont ete saisies par un commercant doit en principe s'adresser d'abord a ce commercant lorsque celui-ci determine la finalite et les moyens du traitement. Le commercant devra disposer d'un moyen de recevoir et traiter ces demandes; l'exploitant l'assistera selon le contrat de sous-traitance.")
p.paragraph("Toute personne peut egalement se renseigner ou exercer un recours aupres de l'Autorite de Protection des Donnees Personnelles du Benin (APDP), selon les voies et procedures applicables.")
p.heading("9. Securite et incidents")
for item in [
    "Mesures techniques visibles dans le projet: HTTPS et cookies de session securises en production, cookies JWT HttpOnly, protection CSRF, controle d'acces, limitation de tentatives, separation des boutiques, journalisation et liens signes de courte duree pour certains fichiers.",
    "Aucune mesure ne garantit un risque nul. L'exploitant doit maintenir les acces restreints, les secrets hors du code, les mises a jour, les sauvegardes testees et la surveillance des fournisseurs.",
    "En cas d'incident, l'exploitant evaluera le risque, documentera l'evenement et notifiera l'APDP et/ou les personnes concernees lorsque la loi l'exige. Le delai, le responsable et le canal d'escalade doivent etre etablis dans une procedure interne.",
]: p.bullet(item, size=8.9, leading=12.5)
pages.append(p)

# Page 5: cookies, voice, merchant duties, review checklist.
p = Page(5, "Fonctions et obligations")
p.y = 765
p.heading("10. Cookies, stockage local, micro et camera")
p.paragraph("Les cookies de session sont utilises pour authentifier les acces; le backend configure en production des cookies securises et HttpOnly pour les jetons de session. Le navigateur conserve aussi localement certaines preferences d'interface et un resume de profil necessaire a l'interface. Le code examine ne montre pas de cookie publicitaire; verifier l'ensemble des scripts tiers et le besoin d'un bandeau de consentement selon les regles applicables.")
p.paragraph("La fonction de dictee demande l'acces au microphone a l'initiative de l'utilisateur afin de reconnaitre des informations de produit et les remplir dans les champs. L'application ne doit pas conserver les enregistrements audio selon l'implementation examinee; la reconnaissance peut toutefois transmettre ou traiter l'audio via le navigateur ou son fournisseur. Afficher une information claire avant le premier usage et preciser le fournisseur et les parametres apres verification technique.")
p.paragraph("Le scanner de code utilise la camera lorsque l'utilisateur lance le scan. L'application lit le code pour remplir le champ; ne pas conserver d'image ou de flux video si cela n'est pas necessaire. L'utilisateur peut refuser l'autorisation et saisir le code manuellement.")
p.heading("11. Obligations des commercants")
for item in [
    "N'enregistrer que les informations necessaires sur les clients et fournisseurs, et informer les personnes de l'usage qui en est fait.",
    "S'assurer qu'il existe un fondement valable pour collecter et utiliser les coordonnees; obtenir le consentement lorsque requis.",
    "Ne pas saisir de donnees sensibles ou de secrets de paiement dans les notes, la dictee ou les champs libres.",
    "Proteger les identifiants, limiter les acces aux employes autorises et signaler rapidement une perte d'acces ou un incident.",
    "Utiliser les fonctions d'export, d'archivage et de demande de suppression en tenant compte des obligations de conservation applicables.",
]: p.bullet(item)
p.heading("12. Modifications")
p.paragraph("La version publiee doit afficher sa date d'entree en vigueur. Toute modification importante sera portee a la connaissance des utilisateurs par un canal approprie; lorsqu'un nouveau consentement est necessaire, il sera recueilli avant le nouveau traitement. Les versions anterieures devraient etre archivees.")
p.callout("A confirmer avant publication", "Remplacer le nom temporaire; confirmer identite et adresse de l'exploitant; valider les bases juridiques; cartographier les prestataires, pays et contrats; fixer les durees; verifier les formalites APDP; documenter voix/camera et cookies; organiser les demandes de droits et les incidents.", (1.00, 0.97, 0.90))
pages.append(p)

# Page 6: approval and signatures.
p = Page(6, "Revue et approbation")
p.y = 765
p.heading("13. Revue et approbation par le juriste / avocat")
p.paragraph("Juriste ou avocat : veuillez examiner chaque point ci-dessous au regard des traitements reels et des pieces mises a votre disposition. Cochez les points verifies, inscrivez les corrections et reserves, puis indiquez clairement si vous approuvez la publication ou si des conditions restent a satisfaire.")
checks = [
    "Identite juridique de l'exploitant, adresse et coordonnees de contact verifiees.",
    "Role responsable/sous-traitant pour les donnees des commercants, clients et fournisseurs clarifie; contrat de sous-traitance examine.",
    "Finalites et fondements juridiques examines categorie par categorie; information des personnes validee.",
    "Formalites prealables, declaration, autorisation ou avis requis aupres de l'APDP determines et preuve conservee.",
    "Prestataires, entites, sous-traitants, pays, garanties et transferts de donnees verifies; contrats adequats.",
    "Delais de conservation, archivage, suppression, sauvegardes et demandes d'effacement fixes et realisables.",
    "Cookies, localStorage, API micro/camera, reconnaissance vocale et destinataire du flux audio documentes.",
    "Droits des personnes, canal de demande, procedure d'incident et eventuelles notifications valides.",
    "Nom de l'application verifie (disponibilite marque, denominaison et nom de domaine) avant usage public.",
    "Texte final concordant avec les traitements, ecrans de consentement, CGU et contrats effectivement en vigueur.",
]
for item in checks:
    p.text(LEFT, p.y, "[  ]", 9.2, "F2", GREEN)
    lines = wrap(item, 8.8, WIDTH - 26)
    p.text(LEFT + 26, p.y, lines[0], 8.8, "F1", INK)
    p.y -= 12.2
    for ln in lines[1:]:
        p.text(LEFT + 26, p.y, ln, 8.8, "F1", INK); p.y -= 12.2
    p.y -= 3
p.heading("Observations, corrections et conditions de publication", 2)
for _ in range(4):
    p.line(LEFT, p.y, RIGHT, p.y, LINE, 0.7); p.y -= 23
p.heading("Decision, dates et signatures", 2)
p.paragraph("Developpeur : confirmez les informations techniques du projet et signez pour la transmission de cette version. Juriste / avocat : indiquez votre decision et signez apres revue. L'exploitant confirme separement les renseignements juridiques et operationnels qui relevent de sa responsabilite. La date d'approbation est celle de la validation juridique; la date d'entree en vigueur est celle prevue pour la publication.", 8.8, 12.5)
p.text(LEFT, p.y, "Decision juridique:", 8.5, "F2", NAVY)
p.text(LEFT + 102, p.y, "[  ] Approuve pour publication", 8.5, "F1", INK)
p.text(LEFT + 300, p.y, "[  ] A corriger / completer", 8.5, "F1", INK)
p.y -= 23
p.text(LEFT, p.y, "DEVELOPPEUR / REPRESENTANT DU PROJET", 8, "F2", NAVY)
p.text(LEFT + 250, p.y, "JURISTE / AVOCAT", 8, "F2", NAVY)
p.y -= 35
p.text(LEFT, p.y, "Nom:", 8.5, "F1", MUTED); p.line(LEFT + 34, p.y - 2, LEFT + 226, p.y - 2)
p.text(LEFT + 250, p.y, "Nom:", 8.5, "F1", MUTED); p.line(LEFT + 284, p.y - 2, RIGHT, p.y - 2)
p.y -= 29
p.text(LEFT, p.y, "Qualite:", 8.5, "F1", MUTED); p.line(LEFT + 45, p.y - 2, LEFT + 226, p.y - 2)
p.text(LEFT + 250, p.y, "Barreau / qualite:", 8.5, "F1", MUTED); p.line(LEFT + 339, p.y - 2, RIGHT, p.y - 2)
p.y -= 39
p.text(LEFT, p.y, "Signature:", 8.5, "F1", MUTED); p.line(LEFT + 55, p.y - 2, LEFT + 226, p.y - 2)
p.text(LEFT + 250, p.y, "Signature et cachet:", 8.5, "F1", MUTED); p.line(LEFT + 347, p.y - 2, RIGHT, p.y - 2)
p.y -= 30
p.text(LEFT, p.y, "Date d'approbation:", 8.5, "F1", MUTED); p.line(LEFT + 100, p.y - 2, LEFT + 226, p.y - 2)
p.text(LEFT + 250, p.y, "Date d'entree en vigueur:", 8.5, "F1", MUTED); p.line(LEFT + 366, p.y - 2, RIGHT, p.y - 2)
pages.append(p)

# Page 7: sources and unresolved factual register.
p = Page(7, "Sources et points ouverts")
p.y = 765
p.heading("14. Sources officielles de reference")
p.paragraph("Ces sources servent de reperes de travail pour la revue. Le juriste doit consulter les versions officielles en vigueur et determiner les textes applicables au traitement et au territoire reels.")
for title, url in [
    ("APDP Benin - Loi n° 2017-20 portant Code du numerique, Livre V", "https://archive.apdp.bj/lois/la-loi-n-2017-20-portant-code-du-numerique-en-republique-du-benin/"),
    ("APDP Benin - Lois et textes de reference", "https://archive.apdp.bj/lois/"),
    ("APDP Benin - Outils de conformite", "https://archive.apdp.bj/les-outils-de-la-conformite/"),
    ("APDP Benin - Politique de confidentialite et engagements publies", "https://service.apdp.bj/mise_en_conformite/politique_de_confidentialite"),
]:
    p.text(LEFT, p.y, title, 9.2, "F2", NAVY); p.y -= 14
    for ln in wrap(url, 8.0, WIDTH):
        p.text(LEFT + 9, p.y, ln, 8.0, "F1", GREEN); p.y -= 11
    p.y -= 8
p.heading("15. Registre des informations a completer", 2)
for item in [
    "Nouveau nom commercial et domaine definitifs; disponibilite de marque et titularite.",
    "Denomination, forme juridique, RCCM/IFU ou identifiants applicables, adresse et representant.",
    "Adresse dediee aux demandes relatives aux donnees; personne responsable et delai de reponse.",
    "Regions des bases et fichiers, entites contractantes et pays de Railway/Cloudinary/FedaPay/Brevo/Vonage/Sentry.",
    "Etat des formalites APDP et documents de preuve; bases juridiques validees et registre des traitements.",
    "Table des durees de conservation, procedure d'effacement et cycle de sauvegardes restaure/teste.",
    "Fournisseur et comportement de la reconnaissance vocale selon navigateurs/appareils supportes.",
    "Liste exhaustive des cookies, stockages navigateur, outils d'analyse, journaux et traceurs.",
    "Canal de plainte aupres de l'APDP et references de contact officielles actualisees.",
]: p.bullet(item, size=8.8, leading=12.3)
p.callout("Decision de publication", "Apres avis juridique, produire une version finale numerotee, faire concorder les textes de l'application avec les pratiques reelles, recueillir les approbations/date, publier la politique avant les traitements correspondants et conserver cette version signee.", (0.94, 0.96, 0.99))
pages.append(p)


def build_pdf(path, all_pages):
    objects = []
    def add(obj):
        objects.append(obj if isinstance(obj, bytes) else obj.encode("latin-1"))
        return len(objects)
    catalog_id = add(b"")
    pages_id = add(b"")
    regular_id = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    bold_id = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    page_ids = []
    for page in all_pages:
        page.footer()
        stream = "\n".join(page.ops).encode("cp1252", errors="replace")
        stream_id = add(b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream")
        page_id = add(f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] /Resources << /Font << /F1 {regular_id} 0 R /F2 {bold_id} 0 R >> >> /Contents {stream_id} 0 R >>")
        page_ids.append(page_id)
    objects[catalog_id - 1] = f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode("ascii")
    objects[pages_id - 1] = (f"<< /Type /Pages /Count {len(page_ids)} /Kids [" + " ".join(f"{i} 0 R" for i in page_ids) + "] >>").encode("ascii")
    buf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for idx, obj in enumerate(objects, 1):
        offsets.append(len(buf))
        buf.extend(f"{idx} 0 obj\n".encode("ascii"))
        buf.extend(obj)
        buf.extend(b"\nendobj\n")
    xref = len(buf)
    buf.extend(f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode("ascii"))
    for offset in offsets[1:]:
        buf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    buf.extend(f"trailer\n<< /Size {len(objects)+1} /Root {catalog_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(buf)


build_pdf(OUT, pages)
print(f"Created: {OUT}")
print(f"Pages: {len(pages)}; bytes: {OUT.stat().st_size}")
for idx, page in enumerate(pages, 1):
    if page.y < 62:
        print(f"WARNING: page {idx} content approaches footer: y={page.y:.1f}")
    print(f"Page {idx}: content bottom y={page.y:.1f}")
