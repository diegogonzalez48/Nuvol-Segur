# L5 · Claus i secrets

!!! abstract "En 1 minut"
    La clau que no existeix no es pot filtrar. Avui gairebé tot es pot fer amb credencials **temporals**.

## On s'escapen

| Lloc | Exemple |
| --- | --- |
| Repositoris | Al codi, o a l'**historial** d'un que es va fer públic |
| Imatges de contenidor | Un `.env` copiat a dins |
| Registres | L'ordre sencera, amb la clau |
| Portàtils | `~/.aws/credentials`: els lladres de credencials hi van directes |
| Xats i tiquets | «Et passo la clau per aquí» |
| Aplicacions de mòbil i web | Es descarreguen; es poden llegir |

Els robots troben una clau publicada en **minuts**.

## Substituir-les

| Qui la fa servir | En lloc d'una clau fixa |
| --- | --- |
| Una persona | Inici de sessió amb el directori de l'empresa i segon factor |
| Una màquina del núvol | Un **rol** |
| GitHub Actions o GitLab | **OIDC**: el núvol confia en aquell repositori i aquella branca |
| Un servidor de fora | Certificat amb *IAM Roles Anywhere*, o una clau amb poquíssim permís |

Amb OIDC, no hi ha res a la configuració del repositori. Però **limita'l bé**: si confies en «qualsevol repositori de GitHub», hi entra qualsevol repositori de GitHub.

## Si no hi ha més remei

- [ ] Una clau per programa. Mai compartida.
- [ ] El mínim permís, i si pot ser només des d'una adreça.
- [ ] Data de canvi al calendari.
- [ ] Les que fa 90 dies que no es fan servir, fora.

```bash
aws iam list-access-keys --user-name ci-desplega
aws iam get-access-key-last-used --access-key-id AKIA…
```

## Canviar una clau sense aturar res

1. Crea la segona (cada usuari en pot tenir **dues**).
2. Canvia el programa.
3. **Desactiva** la vella. Encara no l'esborris.
4. Un dia sense queixes: esborra-la.

Desactivar es pot desfer; esborrar, no.

!!! danger "🔒 I si s'ha filtrat, no hi ha pas 4"
    Desactiva **ara** i arregla el programa després. Esborrar el commit no serveix de res: ja l'han copiat. És el [lab 2](labs/lab2.md).

## Els altres secrets

Contrasenyes de bases de dades, claus d'altres serveis: en un **gestor de secrets**, i que el programa els demani en engegar amb el seu rol. En variables d'entorn es veuen a la consola i als volcats d'errors.

## Comprova què has après

??? question "Un usuari té dues claus actives. És sospitós?"
    Pot ser una rotació a mig fer… o un intrús que se n'ha fet una. Mira quan es va crear, des d'on s'ha fet servir i qui ho va demanar.

??? question "Has tret la clau del repositori i l'has fet privat. Estàs bé?"
    No. Considera-la robada: desactiva-la i revisa què s'ha fet amb ella.
