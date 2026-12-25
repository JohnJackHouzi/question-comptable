# question-comptable

**Pose ta question de comptabilité. Le plugin va chercher la réponse dans les sources officielles.**

Pour Claude Code. TVA, impôts, cotisations, factures, statuts, dividendes, clôture, client étranger, courrier du
fisc : il cherche le texte en vigueur, calcule, cite ses liens et dit ce qui reste à confirmer.

Il ne sait rien de toi au départ. Micro-entrepreneur, indépendant, société, association ou particulier : il
relève ce que dit ta question, et te demande au plus trois précisions si la réponse en dépend.

## Exemples

- « Je suis graphiste en micro-entreprise, j'ai payé de la pub à Meta. Je dois déclarer quelque chose ? »
- « Combien mettre de côté sur 30 000 € de prestations ? »
- « Je peux déduire mon ordinateur ? »
- « Quelle mention sur ma facture pour un client suisse ? »
- « Micro-entreprise ou SASU, avec 60 000 € par an ? »
- « J'ai reçu ce courrier des impôts » (en cachant ton nom et tes numéros)

## L'installer

Dans Claude Code (terminal ou application, onglet Code) :

```
/plugin marketplace add JohnJackHouzi/question-comptable
/plugin install question-comptable@question-comptable
```

À partir d'un dossier reçu en zip : le décompresser, puis `/plugin marketplace add <chemin du dossier>` et la même
deuxième ligne. Ensuite, poser sa question normalement, ou commencer par `/question-comptable`.

Sans Claude Code : copier `MEGA-PROMPT.txt` au début d'une conversation avec une autre IA qui a accès au web.

## Comment il répond

La réponse d'abord, puis la règle, ton cas, quoi faire et pour quand, le degré de certitude et les sources.

## Ce qu'il y a dedans

| Élément | Rôle |
|---|---|
| Le skill `question-comptable` | La méthode : comprendre, chercher, calculer, répondre |
| Des fiches | Où chercher par sujet et par pays, chiffres français datés, statuts, étranger, Israël |
| `scripts/calculs.py` | TVA, micro-entreprise, impôt sur le revenu, sociétés, dividendes, amortissement. Python 3, rien à installer |
| Le connecteur `droit-francais` | Lois, codes et décisions françaises (données Légifrance) |
| `MEGA-PROMPT.txt` | La même méthode à copier dans Perplexity, Gemini, ChatGPT ou DeepSeek |

La France est couverte en détail, Israël en résumé. Pour les autres pays, il applique la même méthode sur les
sites officiels, avec moins de certitude.

## Vie privée

Tes recherches passent par la recherche web de Claude et par le serveur droit.studjoow.com, tenu par l'auteur
du plugin (essai gratuit limité en nombre d'appels, conditions sur le site). Le plugin a pour consigne de ne
jamais y mettre ton nom, un IBAN ou un numéro fiscal. Un profil n'est enregistré que si tu le demandes, dans un
fichier sur ta machine : `~/.claude/question-comptable/profil.md`.

## Limites

De l'information, pas un avis d'expert-comptable ni d'avocat. Le plugin ne tient pas de comptabilité, ne
dépose et ne paie rien. Les chiffres des fiches datent du 25/12/2026 et sont revérifiés à chaque question.

Licence MIT.
