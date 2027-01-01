# Núvol segur

**🌐 Web: <https://diegogonzalez48.github.io/Nuvol-Segur/>**

Permisos, dipòsits, xarxes, secrets i costos al núvol, practicat en un **AWS simulat** al teu ordinador ([moto](https://github.com/getmoto/moto)): sense compte, sense targeta i sense gastar. CFGS ASIX, perfil professional en ciberseguretat (suport per a 1665, 0374, C037, C038 i 0379). Unes 11 hores.

| Carpeta | Què fa |
| --- | --- |
| `exemples/permisos` | Avalua polítiques: «pot fer això?» |
| `exemples/lab1` | Munta una empresa amb vuit errors i els busca |
| `exemples/lab2` | Una clau publicada i els rastres d'un intrús |

Els guions es neguen a connectar amb res que no sigui `127.0.0.1` o `localhost`.

## Proves

```bash
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r exemples/requirements.txt
.venv/bin/python proves/prova.py
```

A GitHub, amb Ubuntu 26.04, quan canvien els guions i l'1 de cada mes. Les ordres dels laboratoris s'han provat amb l'AWS CLI versió 1 contra el simulador.

**No provat:** cap núvol de debò (AWS, Azure ni Google), l'AWS CLI versió 2, i els laboratoris amb alumnat. El simulador no aplica els permisos.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
