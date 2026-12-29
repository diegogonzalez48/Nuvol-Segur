# L3 · Els dipòsits

!!! abstract "En 1 minut"
    Avui un dipòsit neix privat i xifrat. Es fa públic perquè algú **ho canvia** per arreglar un problema i no ho torna a mirar.

## Les capes

| Capa | Què fa | De fàbrica |
| --- | --- | --- |
| **Bloqueig d'accés públic** | Encara que algú s'equivoqui, no surt | Activat des de l'abril de 2023 |
| Llistes de control (ACL) | El sistema antic | Desactivades |
| Política del dipòsit | Qui hi entra | Buida |
| Xifratge | Protegeix el disc, **no l'accés** | Activat |
| **Versions** | Recuperar el que s'ha esborrat o xifrat | **Desactivades** |
| Registre d'accessos | Saber qui ho ha llegit | **Desactivat** |

!!! danger "🔒 «Està xifrat» no vol dir «està protegit»"
    El proveïdor desxifra per a **qui tingui permís**. Si el permís és «tothom», ho desxifra per a tothom. El xifratge del disc protegeix de qui robi el disc.

## Veure-ho

Amb el [lab 1](labs/lab1.md) muntat:

```bash
curl http://127.0.0.1:5000/empresa-lab-nomines/2027/gener.csv
```

```text
nom,import
exemple,0
```

Sense usuari i sense contrasenya. Aquesta és la prova que val: **mirar-ho des de fora**, no llegir la configuració.

La política culpable:

```json
{"Effect": "Allow", "Principal": "*", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::empresa-lab-nomines/*"}
```

`"Principal": "*"` és **tothom**, no «tothom de l'empresa».

## Compartir sense obrir

| Necessites | Fes servir |
| --- | --- |
| Que un client baixi **un** fitxer | Enllaç signat, que caduca |
| Un web públic | Una xarxa de distribució al davant i el dipòsit privat |
| Que una altra empresa hi entri | Un rol per a ells, amb límit |

```bash
aws s3 presign s3://empresa-lab-web/informe.pdf --expires-in 600
```

Qui tingui l'enllaç, hi entra: dura poc i no s'envia a una llista.

## Contra el ransomware

Algú amb la clau bona pot esborrar-ho tot o xifrar-ho a sobre. Ho atura:

1. **Versions**: esborrar només amaga.
2. **Bloqueig d'objectes** (*Object Lock*) en mode de compliment: ni l'administrador pot esborrar abans de la data.
3. La còpia en **un altre compte**, amb altres claus.

Més a [Còpies segures](https://diegogonzalez48.github.io/Copies-Segures/).

!!! warning "Versions sense neteja = factura"
    Cada versió vella es paga. Posa una regla de cicle de vida: esborrar les versions antigues al cap de, per exemple, 90 dies.

## Comprova què has après

??? question "Un programador diu: «el nom del dipòsit no el sap ningú»."
    El nom surt a enllaços, codi i certificats, i hi ha gent que en prova milions. El secret ha de ser la credencial, no l'adreça.

??? question "Vols un web estàtic públic. Has de desactivar el bloqueig?"
    No cal: amb una xarxa de distribució al davant, el dipòsit continua privat i només ella hi entra.
