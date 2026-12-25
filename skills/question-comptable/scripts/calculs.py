#!/usr/bin/env python3
"""Calculs comptables courants. Aucune dépendance, aucune donnée envoyée. Barèmes datés."""
import argparse
from decimal import Decimal as D, ROUND_HALF_UP

VERIFIE_LE = "25/12/2026"
# Micro 2026 : plafond, abattement, cotisations, versement libératoire, franchise TVA (base, majoré)
MICRO = {
    "vente": (203100, "0.71", "0.123", "0.01", 85000, 93500),
    "services": (83600, "0.50", "0.212", "0.017", 37500, 41250),
    "liberal": (83600, "0.34", "0.256", "0.022", 37500, 41250),
    "cipav": (83600, "0.34", "0.232", "0.022", 37500, 41250),
}
IR = [(11600, "0"), (29579, "0.11"), (84577, "0.30"), (181917, "0.41"), (None, "0.45")]
IR_NOM = "barème 2026 sur les revenus 2025"
IS_SEUIL, IS_REDUIT, IS_NORMAL = D(42500), D("0.15"), D("0.25")
DECOTE, DECOTE_TAUX, DEMI_PART = {False: D(897), True: D(1483)}, D("0.4525"), D(1807)
PFU_IMPOT, PFU_SOCIAL, CSG_DEDUCTIBLE = D("0.128"), D("0.186"), D("0.068")
PASS = D(48060)  # plafond annuel de la Sécurité sociale 2026
IL_TRANCHES = [(84120, "0.10"), (120720, "0.14"), (228000, "0.20"), (301200, "0.31"),
               (560280, "0.35"), (721560, "0.47"), (None, "0.50")]
IL_POINT, IL_SEUIL, IL_PLAFOND = D(2904), D(7703), D(51910)
IL_BL, IL_SANTE, IL_DEDUCTIBLE = (D("0.0447"), D("0.1283")), (D("0.0323"), D("0.0517")), D("0.52")
IL_PENSION = [(D("6884.50"), D("0.0445")), (D(13769), D("0.1255"))]


def r(x):
    return D(x).quantize(D("0.01"), ROUND_HALF_UP)


def f(x):
    return f"{r(x):,.2f}".replace(",", " ").replace(".", ",")


def pct(x):
    return f"{(D(x) * 100).quantize(D('0.1'), ROUND_HALF_UP)}".replace(".", ",") + " %"


def nb(x):
    propre = str(x).replace("\u00a0", "").replace("\u202f", "").replace(" ", "").replace(",", ".")
    try:
        n = D(propre.rstrip("%€"))
        if n.is_finite():
            return n
    except ArithmeticError:
        pass
    raise argparse.ArgumentTypeError(f"« {x} » n'est pas un nombre (exemples : 1500 ; 49,90 ; \"12 000\")")


def positif(x):
    n = nb(x)
    if n < 0:
        raise argparse.ArgumentTypeError("un montant positif est attendu")
    return n


def strict(x):
    n = nb(x)
    if n <= 0:
        raise argparse.ArgumentTypeError("un nombre supérieur à zéro est attendu")
    return n


def progressif(base, tranches):
    total, bas = D(0), D(0)
    for plafond, taux in tranches:
        haut = base if plafond is None else min(base, D(plafond))
        if haut > bas:
            total += (haut - bas) * D(taux)
            bas = haut
    return total


def tva(montant, taux, depuis="ttc"):
    t = D(taux) / 100
    if depuis == "ht":
        ht, taxe = r(montant), r(D(montant) * t)
        return ht, taxe, ht + taxe
    ht = r(D(montant) / (1 + t))
    return ht, r(montant) - ht, r(montant)


def micro(ca, activite, liberatoire=False):
    plafond, abat, cot, vl, base, majore = MICRO[activite]
    ca = D(ca)
    return dict(plafond=plafond, base=base, majore=majore, cotisations=r(ca * D(cot)),
                imposable=r(max(ca - max(ca * D(abat), D(305)), D(0))),
                impot=r(ca * D(vl)) if liberatoire else None)


def impot_revenu(revenu, parts=None, couple=False):
    """Barème, plafond des demi-parts ordinaires, puis décote."""
    base = D(2) if couple else D(1)
    parts = base if parts is None else D(parts)
    brut = progressif(D(revenu) / parts, IR) * parts
    if parts > base:
        brut = max(brut, progressif(D(revenu) / base, IR) * base - DEMI_PART * (parts - base) * 2)
    return r(max(brut - max(DECOTE[couple] - DECOTE_TAUX * brut, D(0)), D(0)))


def dividendes(montant, autres=0, parts=None, couple=False):
    """Rend (prélèvements sociaux, impôt forfaitaire, impôt en plus au barème)."""
    m, a = D(montant), D(autres)
    imposable = m * D("0.60") - m * CSG_DEDUCTIBLE
    bareme = impot_revenu(a + imposable, parts, couple) - impot_revenu(a, parts, couple)
    return r(m * PFU_SOCIAL), r(m * PFU_IMPOT), bareme


def cotisation_maladie(revenus_capital, activite=0):
    """Cotisation subsidiaire : CSS D380-1."""
    a = min(D(revenus_capital), 8 * PASS)
    return r(max(a - PASS / 2, D(0)) * D("0.065") * max(1 - D(activite) / (PASS / 5), D(0)))


def impot_societes(benefice, reduit=True):
    b = max(D(benefice), D(0))
    return r(min(b, IS_SEUIL) * IS_REDUIT + max(b - IS_SEUIL, D(0)) * IS_NORMAL) if reduit else r(b * IS_NORMAL)


def capitaux(capital, resultats):
    propres = D(capital) + sum(D(x) for x in resultats)
    return propres, D(capital) / 2, propres < D(capital) / 2


def amortissement(prix, annees, mois=12):
    """Linéaire, première année au prorata des mois, solde en dernière ligne."""
    annuite, reste, lignes = D(prix) / annees, r(prix), []
    premiere = r(annuite * mois / 12)
    lignes.append(premiere)
    reste -= premiere
    while reste > 0:
        d = min(r(annuite), reste)
        if reste - d < D("0.05"):
            d = reste
        lignes.append(d)
        reste -= d
    return lignes


def retard(montant, jours, taux):
    return r(D(montant) * D(taux) / 100 * D(jours) / 365)


def israel(benefice, points="2.25"):
    b, (t1, t2) = D(benefice), IL_BL
    mois = b / 12
    if mois > IL_SEUIL:
        mois = (mois + IL_SEUIL * IL_DEDUCTIBLE * (t2 - t1)) / (1 + IL_DEDUCTIBLE * t2)
    else:
        mois = mois / (1 + IL_DEDUCTIBLE * t1)
    mois = min(mois, IL_PLAFOND)
    bas, haut = min(mois, IL_SEUIL), max(mois - IL_SEUIL, D(0))
    bl = (bas * t1 + haut * t2) * 12
    sante = (bas * IL_SANTE[0] + haut * IL_SANTE[1]) * 12
    impot = max(progressif(max(b - bl * IL_DEDUCTIBLE, D(0)), IL_TRANCHES) - IL_POINT * D(points), D(0))
    pension = progressif(min(b / 12, IL_PENSION[-1][0]), IL_PENSION) * 12
    return dict(bl=r(bl), sante=r(sante), impot=r(impot), pension=r(pension))


def test():
    assert tva("49.90", "5.5") == (D("47.30"), D("2.60"), D("49.90"))
    assert tva(100, 20, "ht") == (D(100), D(20), D(120))
    m = micro(30000, "services")
    assert m["cotisations"] == D(6360) and m["imposable"] == D(15000) and m["impot"] is None
    assert micro(10000, "vente", True)["impot"] == D(100)
    assert micro(400, "liberal")["imposable"] == D(95) and micro(100, "vente")["imposable"] == 0
    assert impot_revenu(11600) == 0 and impot_revenu(29579) == r("1975.59")  # 1 977,69 moins 2,10 de décote
    assert impot_revenu(80000, 2, True) == 2 * impot_revenu(40000)
    assert impot_revenu(17214) < 1 and abs(impot_revenu(18088) - D("139.60")) < D("0.05")
    assert impot_revenu(90000, 1) - impot_revenu(90000, D("1.5")) == 1807
    assert dividendes(34000)[:2] == (D(6324), D(4352)) and dividendes(34000)[2] == impot_revenu(18088)
    assert cotisation_maladie(34000) == r("648.05") and cotisation_maladie(20000) == 0
    assert cotisation_maladie(34000, 9612) == 0 and cotisation_maladie(34000, 4806) == r("324.03")
    assert impot_revenu(200000) == r("1977.69") + r("16499.40") + r("39909.40") + r("8137.35")
    assert impot_societes(50000) == D(8250) and impot_societes(-10) == 0 and impot_societes(1000, False) == 250
    assert capitaux(200, [-150])[2] is True and capitaux(200, [-100])[2] is False
    for prix, ans, mois in [(3000, 3, 12), (3000, 3, 4), (1000, 3, 12), (999, 5, 7), (100, 1, 12)]:
        a = amortissement(prix, ans, mois)
        assert sum(a) == prix and len(a) == ans + (mois < 12), (prix, ans, mois, a)
    assert retard(1000, 365, 10) == 100
    i = israel(12000 * 12)  # exemple officiel btl.gov.il : 3 864 par trimestre
    assert abs((i["bl"] + i["sante"]) / 4 - 3864) < 1 and israel(0)["impot"] == 0
    assert abs(israel(13769 * 12)["pension"] - 14044) < 2
    assert nb("12 000") == 12000 and nb("49,90") == D("49.90") and nb("20%") == 20
    for faux in ("abc", "nan", "", "inf"):
        try:
            nb(faux)
        except argparse.ArgumentTypeError:
            continue
        raise AssertionError(faux)
    print("Tous les tests passent.")


def main():
    class Analyseur(argparse.ArgumentParser):
        def error(self, message):
            self.exit(2, f"Commande mal écrite : {message}\nMontant avec un espace : entre guillemets, \"12 000\". Aide : {self.prog} --help\n")

    p = Analyseur(description=f"Calculs comptables, barèmes relevés le {VERIFIE_LE}", add_help=False)
    p.add_argument("--aide", "-h", "--help", action="help", help="Affiche cette aide")
    s = p.add_subparsers(dest="c", required=True, metavar="calcul")

    def cmd(nom, aide):
        return s.add_parser(nom, help=aide, description=aide)

    a = cmd("tva", "HT, TVA et TTC : tva 49,90 5,5 (depuis le TTC) ; ajouter --ht si le montant est hors taxe")
    a.add_argument("montant", type=positif); a.add_argument("taux", type=positif, nargs="?", default=D(20)); a.add_argument("--ht", action="store_true")
    a = cmd("micro", "Cotisations et impôt en micro-entreprise : micro 30000 services")
    a.add_argument("ca", type=positif); a.add_argument("activite", choices=sorted(MICRO)); a.add_argument("--liberatoire", action="store_true")
    def foyer(a):
        a.add_argument("--parts", type=strict, help="nombre de parts (1 par défaut, 2 pour un couple)")
        a.add_argument("--couple", action="store_true", help="mariés ou pacsés, déclaration commune")

    a = cmd("ir", "Impôt sur le revenu : ir 35000 --couple --parts 2,5")
    a.add_argument("revenu", type=positif, help="revenu net imposable du foyer"); foyer(a)
    a = cmd("is", "Impôt sur les sociétés : is 50000")
    a.add_argument("benefice", type=nb); a.add_argument("--sans-taux-reduit", action="store_true")
    a = cmd("dividendes", "Dividendes reçus en France, forfait et barème : dividendes 34000 --autres 0")
    a.add_argument("montant", type=positif); foyer(a)
    a.add_argument("--autres", type=positif, default=D(0), help="autres revenus nets imposables du foyer")
    a.add_argument("--activite", type=positif, default=D(0), help="revenus d'activité (cotisation maladie)")
    a = cmd("capitaux", "Capital, puis résultats des années (pertes : capitaux -- 1000 -300 -400)")
    a.add_argument("capital", type=positif); a.add_argument("resultats", type=nb, nargs="+")
    a = cmd("amortissement", "Amortissement linéaire : amortissement 3000 3 --mois 4")
    a.add_argument("prix", type=strict); a.add_argument("annees", type=int, choices=range(1, 51), metavar="annees")
    a.add_argument("--mois", type=int, choices=range(1, 13), default=12, metavar="1-12", help="mois utilisés la première année")
    a = cmd("retard", "Pénalités d'une facture en retard : retard 1500 45 12,4 (montant, jours, taux annuel)")
    a.add_argument("montant", type=positif); a.add_argument("jours", type=positif); a.add_argument("taux", type=positif)
    a = cmd("israel", "Indépendant en Israël, bénéfice annuel en shekels")
    a.add_argument("benefice", type=positif); a.add_argument("--points", type=positif, default=D("2.25"))
    cmd("test", "Vérifie les calculs")
    x = p.parse_args()

    if x.c == "test":
        return test()
    if x.c == "tva":
        ht, t, ttc = tva(x.montant, x.taux, "ht" if x.ht else "ttc")
        print(f"HT {f(ht)} | TVA à {str(x.taux).replace('.', ',')} % : {f(t)} | TTC {f(ttc)}")
    elif x.c == "micro":
        m = micro(x.ca, x.activite, x.liberatoire)
        print(f"Chiffre d'affaires {f(x.ca)} ({x.activite}), taux 2026\nCotisations : {f(m['cotisations'])} (hors contribution à la formation)")
        if m["impot"] is None:
            print(f"Revenu ajouté à l'impôt du foyer : {f(m['imposable'])}\nReste avant impôt et frais réels : {f(x.ca - m['cotisations'])}")
        else:
            print(f"Impôt libératoire : {f(m['impot'])}\nReste avant frais réels : {f(x.ca - m['cotisations'] - m['impot'])}")
        if x.ca > m["majore"]:
            print(f"ATTENTION TVA : seuil majoré de {f(m['majore'])} dépassé, TVA due dès le jour du dépassement")
        elif x.ca > m["base"]:
            print(f"ATTENTION TVA : seuil de {f(m['base'])} dépassé, TVA due au 1er janvier suivant")
        if x.ca > m["plafond"]:
            print(f"ATTENTION : plafond micro de {f(m['plafond'])} dépassé, vérifier la date de sortie du régime")
    elif x.c == "ir":
        parts = x.parts or D(2 if x.couple else 1)
        if x.couple and parts < 2:
            p.error("un couple a au moins 2 parts")
        taux = next(tx for pl, tx in IR if pl is None or x.revenu / parts <= pl)
        print(f"Impôt : {f(impot_revenu(x.revenu, parts, x.couple))} ({IR_NOM}, décote comprise), tranche {pct(taux)}\nSans réductions, crédits ni cas particuliers (parent isolé, invalidité) : contrôler sur impots.gouv.fr")
    elif x.c == "is":
        print(f"Impôt sur les sociétés : {f(impot_societes(x.benefice, not x.sans_taux_reduit))}" + ("" if x.sans_taux_reduit else " (avec le taux réduit de 15 %, sous conditions : CGI 219)"))
    elif x.c == "dividendes":
        if x.couple and x.parts and x.parts < 2:
            p.error("un couple a au moins 2 parts")
        c, i, b = dividendes(x.montant, x.autres, x.parts, x.couple)
        print(f"Prélèvements sociaux : {f(c)}\nAu forfait : impôt {f(i)}, net {f(x.montant - i - c)}\nAu barème : impôt en plus {f(b)}, net {f(x.montant - b - c)} (avec {f(x.autres)} d'autres revenus)")
        m = cotisation_maladie(x.montant, x.activite)
        if m:
            print(f"Cotisation subsidiaire maladie possible : {f(m)}, sans retraite ni chômage dans le couple (CSS L380-2)")
        print("L'option barème vaut pour tous les placements du foyer ; règles à part pour un gérant majoritaire de SARL")
    elif x.c == "capitaux":
        t, m, k = capitaux(x.capital, x.resultats)
        print(f"Capitaux propres {f(t)} | seuil {f(m)} | " + ("SOUS la moitié du capital : consulter les associés" if k else "au-dessus du seuil"))
    elif x.c == "amortissement":
        for n, d in enumerate(amortissement(x.prix, x.annees, x.mois), 1):
            print(f"Année {n} : {f(d)}")
    elif x.c == "retard":
        t = retard(x.montant, x.jours, x.taux)
        print(f"Pénalités {f(t)} + indemnité forfaitaire 40,00 = {f(t + 40)} (entre professionnels ; taux : celui de la facture ou de la loi)")
    elif x.c == "israel":
        t = israel(x.benefice, x.points); tot = t["bl"] + t["sante"] + t["impot"]
        print(f"Barème 2026, estimation\nAssurance nationale {f(t['bl'])} | santé {f(t['sante'])} | impôt {f(t['impot'])}\nTotal {f(tot)} NIS, reste {f(x.benefice - tot)} NIS\nPension obligatoire à verser en plus : {f(t['pension'])} NIS (épargne à son nom)")


if __name__ == "__main__":
    main()
