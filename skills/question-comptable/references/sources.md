# Où chercher

Adresses testées le 25/12/2026. « Robot refusé » : le site marche dans un navigateur, mais refuse
parfois un outil automatique. Une page peut aussi s'ouvrir et n'afficher que « maintenance » : elle ne prouve
rien. Dans les deux cas : chercher la même règle sur un autre site officiel ; sinon s'appuyer sur la recherche
web, conclure « probable » et donner le lien à la personne.

## France, par sujet

| Sujet | Source, dans l'ordre | Mots de recherche |
|---|---|---|
| Texte de loi | Connecteur droit-francais ; https://www.legifrance.gouv.fr (robot refusé) | nom complet du code + numéro |
| Interprétation du fisc | https://bofip.impots.gouv.fr | `site:bofip.impots.gouv.fr` + sujet + « § » |
| Fiche pratique entreprise | https://entreprendre.service-public.gouv.fr | `site:entreprendre.service-public.gouv.fr` + sujet |
| Particulier, revenus, location | https://www.service-public.gouv.fr/particuliers | idem |
| Déclarations, formulaires, notices | https://www.impots.gouv.fr/professionnel | numéro du formulaire (2042-C-PRO, 2065, CA3, 2035) |
| Micro-entreprise, cotisations | https://www.autoentrepreneur.urssaf.fr ; https://www.urssaf.fr (robots refusés) | `site:urssaf.fr` + sujet |
| Simuler un revenu ou un statut | https://mon-entreprise.urssaf.fr | |
| Déclarations sociales, salariés | https://www.net-entreprises.fr ; https://boss.gouv.fr (doctrine sociale, robot refusé) | |
| Comptes, plan comptable | https://www.anc.gouv.fr | « règlement ANC 2014-03 » + compte |
| Créer, modifier, fermer, déposer les comptes | https://formalites.entreprises.gouv.fr ; https://www.inpi.fr | |
| Vérifier une entreprise française | https://annuaire-entreprises.data.gouv.fr | SIREN ou nom |
| Vérifier un numéro de TVA européen | https://ec.europa.eu/taxation_customs/vies/ | |
| Association : impôts, TVA | BOFiP 2659-PGP (impôt sur les sociétés), 1010-PGP (TVA) | « organismes sans but lucratif » + « franchise » |
| Conventions fiscales | https://www.impots.gouv.fr/les-conventions-internationales | nom du pays |
| Facture électronique | https://www.impots.gouv.fr ; fiche service-public | « facturation électronique 2027 » |
| Trouver un expert-comptable | https://annuaire.experts-comptables.org | |

Fiches utiles : TVA franchise F21746 ; seuils micro F32353 ; cotisations micro F36232 ; impôt micro
F23267 ; impôt sur les sociétés F23575 ; dividendes F32963 ; factures F31808 ; comptes F37169 ; dépôt
des comptes F31214 ; **services achetés ou vendus à l'étranger F37527** ; biens dans l'Union F33340 ; numéro de
TVA F23570. Forme : `https://entreprendre.service-public.gouv.fr/vosdroits/F21746`.

## Lire une source sans se tromper

- **La date d'abord.** Les fiches portent « Vérifié le ». Un seuil de début d'année peut avoir été
  modifié depuis par une loi de finances (publiée fin décembre ou en février).
- **BOFiP** : regarder la date dans l'identifiant (BOI-...-20260701) et les mentions « consultation
  publique » ou « rescrit ». Ouvrir la page entière, l'exception est souvent dans les derniers paragraphes.
  Préférer l'adresse courte (`/bofip/1010-PGP.html`) : elle mène à la version du jour.
- **Connecteur** : `ABROGE_DIFF` avec fin au 01/01/2027 veut dire ENCORE en vigueur jusque-là ;
  `VIGUEUR_DIFF`, pas encore. Lire les dates, pas l'étiquette. Le code de la TVA a changé de place au
  01/01/2027 : lire les nouveaux articles par numéro, avec `date=2027-01-02`.
- **Faux refus de `verifier_references`** : il peut dire « non en vigueur » pour un article qui s'arrête au
  01/01/2027, ou « introuvable » pour un article réglementaire en `R*`. Ouvrir alors l'article avec
  `lire_article` : si le texte s'affiche avec des dates qui couvrent les faits, il se cite.
- **Une fiche simplifie.** Quand la réponse tient à un mot, lire l'article de loi.
- **Un résumé de recherche n'est pas une source.** Ouvrir la page avant de citer un chiffre.

## Autres pays

La méthode reste la même : loi, administration fiscale, organisme social. Chercher dans la langue du
pays, citer en français.

| Pays | Fisc | Cotisations et démarches |
|---|---|---|
| Belgique | https://finances.belgium.be (robot refusé) ; lois : https://www.ejustice.just.fgov.be | https://www.inasti.be/fr |
| Suisse | https://www.estv.admin.ch/fr/taxe-sur-la-valeur-ajoutee | https://www.kmu.admin.ch/kmu/fr/home.html ; l'impôt dépend aussi du canton |
| Luxembourg | https://pfi.public.lu/fr.html (TVA) | https://guichet.public.lu/fr/entreprises.html |
| Canada | https://www.canada.ca/fr/services/impots/entreprises.html (robot parfois refusé) | Québec : https://www.revenuquebec.ca (robot refusé) |
| Israël | voir `israel.md` | |
| Union européenne | https://europa.eu/youreurope/business/taxation/vat/index_fr.htm | |

Pour un pays absent du tableau : chercher « tax authority » + pays, garder le site du gouvernement, et
annoncer une certitude plus basse. Renvoyer vers un professionnel local dès que l'enjeu est réel.
