# L0 · L'ordinador d'un altre

!!! abstract "En 1 minut"
    El proveïdor protegeix **el núvol**. Tu protegeixes **el que hi poses**. Gairebé tots els ensurts són a la segona meitat.

## Què llogues

[![A IaaS, PaaS i SaaS, les dades i els usuaris són sempre cosa teva](assets/images/qui-porta-que.svg){ width="800" loading=lazy }](assets/images/qui-porta-que.svg)

| | Exemple | Tu portes | Ells porten |
| --- | --- | --- | --- |
| **IaaS** | Una màquina virtual | Sistema, pegats, tallafocs, dades | Edifici, maquinari, hipervisor |
| **PaaS** | Una base de dades gestionada | Configuració, usuaris, dades | A més, el sistema i els pegats |
| **SaaS** | Correu, ofimàtica | Usuaris, permisos, **dades** | Tota la resta |

Hi ha una fila que és **sempre teva**: qui hi entra i quines dades hi ha.

!!! danger "🔒 «Ja ho fa el núvol»"
    - Les còpies d'una màquina virtual: **no**, si no les demanes.
    - Els pegats del seu sistema operatiu: **no**.
    - Que un dipòsit sigui privat: **de fàbrica sí**, fins que algú ho canvia.
    - Que un empleat acomiadat no hi entri: **no**.

## Què és diferent d'una sala de servidors

| A l'aula | Al núvol |
| --- | --- |
| Per engegar una màquina cal anar-hi | Cal **una clau** |
| La xarxa interna protegeix | La consola és a internet: **la identitat és la muralla** |
| El disc ple avisa | No s'omple mai: **es paga** |
| Un error afecta un equip | Un error es copia a cent en un minut |
| El que esborres deixa rastre al disc | Si no hi havia registre, no en deixa cap |

## Regions

Un núvol són molts centres de dades en **regions**: `eu-south-2` és a l'Aragó, `eu-west-1` a Irlanda. Tu tries on viuen les dades, i importa per la llei, la latència i el preu.

I també per seguretat: **mira totes les regions**, no només la teva. Un intrús engega màquines on tu no mires mai.

## Comprova què has après

??? question "Una base de dades gestionada ha filtrat dades perquè la contrasenya era «admin». De qui és la responsabilitat?"
    Teva. Els pegats i el sistema són d'ells; els usuaris i les contrasenyes, sempre teus.

??? question "Per què diem que la identitat és la muralla?"
    Perquè la consola i l'API són accessibles des de qualsevol lloc. Qui té una credencial bona ja és a dins, sense passar per cap tallafocs.
