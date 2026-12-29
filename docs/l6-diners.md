# L6 · Diners i rastre

!!! abstract "En 1 minut"
    Dues coses s'activen **el primer dia**: un avís de despesa i el registre de tot el que es fa. La factura és, sovint, la primera alarma d'un intrús.

## Per què un tècnic ha de mirar la factura

| Puja… | Pot ser |
| --- | --- |
| Màquines en una regió que no feu servir | **Mineria amb la vostra clau** |
| Trànsit de sortida | Una còpia mal feta, o **s'estan emportant dades** |
| Emmagatzematge, a poc a poc | Versions, instantànies i discos que ningú esborra |
| Registres | Algú ha posat el nivell màxim i se n'ha oblidat |

## Els avisos

Tres, amb correu i a **més d'una persona**: al 50 %, al 80 % i quan la **previsió** passi del pressupost.

!!! danger "🔒 Un avís no és un límit"
    En general, el proveïdor **no atura res** en arribar a la xifra: avisa, i amb hores de retard. El que limita de debò són les **quotes** (quantes màquines grans pots tenir) i prohibir les regions que no fas servir.

## El que es paga sense adonar-se'n

- Una màquina **aturada** continua pagant el disc.
- Un disc que va quedar solt en esborrar la màquina.
- Una adreça pública reservada.
- La passarel·la NAT: per hora i per GB.
- Treure dades cap a internet. Entrar-les sol ser gratis.

**Etiqueta-ho tot**: `projecte`, `responsable`, `caduca`. El que no té etiqueta no se sap de qui és, i ningú s'atreveix a esborrar-ho.

Un truc per a l'aula: tot el que porti `caduca` amb data passada s'esborra sol cada nit.

## El rastre

**CloudTrail** (AWS), *Activity Log* (Azure) o *Cloud Audit Logs* (Google) apunten qui ha fet què, quan i des d'on.

- [ ] Activat per a **totes les regions**.
- [ ] Desat en un dipòsit d'**un altre compte**, amb versions i bloqueig.
- [ ] Accés a les **dades** dels dipòsits delicats: no hi és per defecte, i es paga a part.

Alarmes que valen la pena, i són poques:

| Alarma | Per què |
| --- | --- |
| Entra l'usuari arrel | No hauria de passar mai |
| Algú atura el registre | El primer que fa un intrús |
| Es crea un usuari o una clau | Persistència |
| Es fa públic un dipòsit | L3 |
| Màquines en una regió estranya | Diners |

## Comprova què has après

??? question "Tens un avís de 50 €. Un intrús engega sis màquines enormes el divendres a la nit. Quan te n'assabentes?"
    Quan arribi l'avís, potser hores després, si algú mira el correu el cap de setmana. Per això calen també quotes baixes i una alarma per regions.

??? question "Per què desar el registre en un altre compte?"
    Perquè qui es fa amb el primer compte pot esborrar tot el que hi ha a dins, també les proves.
