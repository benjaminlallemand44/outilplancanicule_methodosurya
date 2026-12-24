"""Définitions des solutions, tirées des encadrés du document de méthode SURYA V2.1 (24/12/2026).

Aide à la lecture des résultats : aucun effet sur les statuts. Clé : bloc de règles. Fautes de frappe corrigées ;
deux écarts avec le document, signalés à SURYA : l'encadré des combles aménagés y porte le titre « Combles perdus »,
et celui des films dit « côté extérieur » alors que la règle FS-3 admet un film intérieur ou extérieur.
"""
_BRASSEURS = ("Brasseurs d'air plafonniers", "Ventilateurs à pales fixés au plafond. Leur objectif est de mettre l'air d'une "
              "pièce en mouvement à basse vitesse, afin de procurer une sensation de fraîcheur en été.")
_DECHARGE = ("Décharge thermique nocturne", "Évacuer la chaleur accumulée dans la structure d'un bâtiment (murs, dalles, "
             "plafonds) pendant la journée, généralement par une ventilation nocturne avec de l'air extérieur plus frais, afin "
             "de limiter la surchauffe le lendemain. Elle peut être réalisée naturellement (ouverture des fenêtres et autres "
             "ouvrants, tirage thermique) ou mécaniquement (VMC, centrale de traitement d'air).")
_CHARGES = ("Charge interne", "Chaleur dégagée à l'intérieur du bâtiment par les occupants, l'éclairage artificiel et les "
            "équipements (informatique, électroménager, appareils de cuisson, etc.). En été, elle s'ajoute aux apports "
            "solaires et peut peser lourd dans la surchauffe, surtout dans les locaux très occupés ou très équipés. Pour la "
            "limiter : éclairage performant (LED) et lumière naturelle, équipements peu énergivores et éteints lorsqu'ils ne "
            "servent pas, regroupement des équipements les plus émissifs dans des locaux moins sensibles, occupation des "
            "locaux adaptée pendant les périodes chaudes.")

DEFINITIONS = {
    "BP": _BRASSEURS, "BS": _BRASSEURS,
    "VN": _DECHARGE, "VM": _DECHARGE,
    "VVE": ("Ventilation des vérandas et verrières", "Les vérandas et verrières accumulent rapidement la chaleur en été sous "
            "l'effet du rayonnement solaire, et l'air chaud stagne en partie haute. Leur ventilation repose sur des ouvrants "
            "(fenêtres, châssis de toit, grilles), manuels ou motorisés, qui évacuent cet air chaud par tirage thermique. Elle "
            "complète les protections solaires et peut aussi servir à la décharge thermique nocturne."),
    "PV": ("Protections parallèles au vitrage", "Dispositifs de protection solaire placés dans un plan parallèle à la fenêtre, "
           "à l'extérieur ou à l'intérieur (volets, stores, brise-soleil orientables, persiennes, etc.). Elles limitent les "
           "apports solaires et l'éblouissement. Les protections intérieures sont nettement moins efficaces que les "
           "protections extérieures : le rayonnement a déjà traversé le vitrage, et une grande partie de la chaleur reste "
           "piégée dans la pièce."),
    "PH": ("Protections perpendiculaires au vitrage", "Aussi appelées protections en saillie : éléments fixes qui dépassent de "
           "la façade au-dessus ou sur les côtés de la fenêtre (casquettes, auvents, débords de toiture, balcons, joues "
           "latérales, etc.). Elles font de l'ombre sur le vitrage et limitent les apports solaires. Leur efficacité et leur "
           "forme dépendent beaucoup de l'orientation."),
    "FS": ("Films solaires", "Fines pellicules, réfléchissantes ou teintées, que l'on colle sur des vitrages existants pour "
           "réduire les apports de chaleur et l'éblouissement. Elles baissent aussi le niveau de lumière naturelle et les "
           "apports gratuits en hiver. Si les vitrages doivent être remplacés, il est possible de choisir directement des "
           "vitrages à contrôle solaire, qui ont le même effet sans film rapporté."),
    "FT": ("Fenêtres de toiture", "Parois vitrées ou translucides, horizontales ou inclinées (fenêtres de toit, lanterneaux, "
           "coupoles et voûtes translucides). Elles sont très exposées au rayonnement solaire estival, et leurs apports de "
           "chaleur dépassent largement ceux des baies verticales. Leur protection est donc essentielle au confort d'été."),
    "TT": ("Toiture-terrasse, en bac acier ou en fibrociment", "Ces toitures sont très exposées au rayonnement solaire "
           "estival. Une isolation performante est indispensable pour limiter la transmission de chaleur vers les locaux situés "
           "dessous, surtout pour les toitures légères, dont la faible inertie n'amortit pas les apports."),
    "CP": ("Combles perdus (plancher isolé sous un comble non aménagé)", "Volumes non aménagés situés entre la toiture et le "
           "plancher haut des locaux. En été, ils peuvent atteindre des températures très élevées sous l'effet du rayonnement "
           "solaire sur la couverture. Les planchers des combles doivent être isolés avec un isolant performant, en bon état et "
           "d'une épaisseur suffisante. Il faut aussi bien ventiler le comble."),
    "CA": ("Combles aménagés (local sous rampants)", "Locaux occupés situés directement sous les rampants de la toiture. Seule "
           "la paroi inclinée les sépare de la couverture, qui chauffe fortement sous le soleil d'été : ils sont donc "
           "particulièrement sensibles à la surchauffe. Les rampants doivent être isolés de façon performante."),
    "VV": ("Vérandas et/ou verrières", "Espaces ou toitures largement vitrés, donc très exposés au rayonnement solaire "
           "estival. Sans protection, l'effet de serre y provoque des surchauffes importantes, qui peuvent aussi se transmettre "
           "aux locaux adjacents. La protection idéale est l'occultation extérieure : store, toile d'ombrage, brise-soleil, "
           "etc. Il faut aussi prévoir des ouvrants pour évacuer la chaleur par ventilation naturelle."),
    "CO": _CHARGES, "CE": _CHARGES, "CQ": _CHARGES,
    "OA": ("Ombrage rapporté adossé au bâtiment", "Structure fixée sur la façade du rez-de-chaussée (voile tendue, auvent, "
           "store banne, pergola ou treille), éventuellement reprise par des mâts ou des éléments existants. Elle crée une zone "
           "d'usage ombragée le long du bâtiment et peut aussi protéger les baies du rez-de-chaussée. Sa mise en œuvre suppose "
           "de vérifier la capacité du support de façade, la tenue au vent et les contraintes de sécurité incendie. Les "
           "protections dimensionnées à l'échelle des baies (casquette, débord, store au droit du vitrage) relèvent des "
           "protections solaires des locaux."),
    "PR": ("Préau existant", "Espace couvert et largement ouvert, qui doit rester un abri frais aux heures chaudes. Une "
           "couverture translucide, sombre ou métallique non isolée, ou des parois trop fermées, peuvent en faire un lieu de "
           "surchauffe. Son adaptation passe par une toiture opaque, claire et si possible isolée, par l'ouverture des parois "
           "pour favoriser la ventilation, et/ou par un sol de teinte claire."),
    "OC": ("Ombrage autoportant ou végétal de la cour", "Dispositifs implantés dans la cour sans ancrage sur le bâtiment : "
           "voiles tendues sur mâts, pergolas, tonnelles, ombrières et plantation d'arbres. Les structures apportent un "
           "ombrage immédiat. Les arbres demandent plusieurs années de croissance, mais ils rafraîchissent l'air par "
           "évapotranspiration en plus de faire de l'ombre. Les deux approches sont complémentaires."),
}
