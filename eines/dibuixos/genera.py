"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def responsabilitat():
    d = Dibuix("qui-porta-que", 440, "Qui porta què",
        "Taula de responsabilitats. A la sala pròpia ho portes tot. Amb IaaS portes del sistema operatiu cap amunt; amb PaaS, la configuració i les dades; amb SaaS, només usuaris i dades, que són sempre teus.")
    cols = (("A l'aula", "el teu servidor"), ("IaaS", "una màquina"), ("PaaS", "una base de dades"), ("SaaS", "correu, ofimàtica")); files = ("Dades", "Usuaris i permisos", "Aplicació", "Sistema i pegats", "Maquinari i xarxa", "Edifici i corrent"); teu = ((1, 1, 1, 1), (1, 1, 1, 1), (1, 1, .5, 0), (1, 1, 0, 0), (1, 0, 0, 0), (1, 0, 0, 0))
    for j, (t, s) in enumerate(cols): d.text(274 + j * 144, 72, t, 16, pes=700); d.text(274 + j * 144, 90, s, 13, SUAU)
    for i, f in enumerate(files):
        y = 100 + i * 42; d.text(28, y + 24, f, 14, anc="start", pes=600)
        for j in range(4):
            v = teu[i][j]; c = "o" if v else "b"; d.caixa(206 + j * 144, y, 136, 36, C[c][1], C[c][0], 6, 1.6); d.text(274 + j * 144, y + 23, {1: "tu", .5: "la configuració, tu", 0: "el proveïdor"}[v], 13 if v == .5 else 14, C[c][0], pes=700)
    d.caixa(22, 96, 756, 84, "none", VERMELL, 8, 2, "7 4")
    d.nota(360, "Les dues files de dalt són sempre teves. Gairebé tots els ensurts passen aquí.", "Les còpies i els pegats d'una màquina virtual no es fan sols: cal demanar-los.")
    return d


def decideix():
    d = Dibuix("com-es-decideix", 380, "Com es decideix un permís",
        "Primer es mira si alguna política ho nega: si és que sí, és no. Després es mira si alguna ho permet: si és que sí, és sí. Si ningú no n'ha dit res, és no.")
    d.bloc(110, 150, 164, 76, "Petició", "qui, acció i cosa", c="g")
    for x, n, t, s, c in ((330, 1, "Algú ho nega?", "Effect: Deny", "v"), (570, 2, "Algú ho permet?", "Effect: Allow", "t")): d.bloc(x, 150, 184, 76, t, s, c=c); d.numero(x - 92, 112, n, C[c][0])
    d.bloc(726, 150, 80, 76, "NO", c="v", ple=True, mida=18)
    d.linia([(194, 150), (234, 150)], TINTA, 2.8, fletxa=True); d.linia([(424, 150), (474, 150)], TINTA, 2.8, fletxa=True); d.text(449, 140, "no", 13, pes=700); d.linia([(664, 150), (682, 150)], TINTA, 2.8, fletxa=True); d.text(673, 136, "no", 13, pes=700)
    for x, t, c in ((330, "NO", "v"), (570, "SÍ", "t")): d.linia([(x, 190), (x, 226)], C[c][0], 3, fletxa=True); d.text(x + 12, 214, "sí", 13, C[c][0], "start", 700); d.bloc(x, 254, 110, 52, t, c=c, ple=True, mida=18)
    d.nota(298, "Un sol «Deny» guanya deu «Allow». I el que no s'ha dit, és que no.", "Dipòsit i contingut són dues coses: …:::empresa-lab-web és llistar; …:::empresa-lab-web/* és llegir.")
    return d


desa(responsabilitat, decideix)
