# L7 · Els altres núvols, i sortir-ne

!!! abstract "En 1 minut"
    Les idees són les mateixes i canvien els noms. I abans d'entrar en un núvol, val la pena saber com en sortiries.

## Diccionari

| Idea | AWS | Azure | Google Cloud |
| --- | --- | --- | --- |
| Compte que es paga | Compte | Subscripció | Projecte |
| Identitat i permisos | IAM | Entra ID + RBAC | IAM |
| Identitat d'una màquina | Rol | Identitat administrada | Compte de servei |
| Dipòsit | S3 | Blob Storage | Cloud Storage |
| Màquina virtual | EC2 | Virtual Machines | Compute Engine |
| Xarxa | VPC | VNet | VPC |
| Tallafocs de la màquina | Grup de seguretat | NSG | Regles de tallafocs |
| Entrar sense obrir ports | Session Manager | Bastion | IAP |
| Registre | CloudTrail | Activity Log | Cloud Audit Logs |
| Secrets | Secrets Manager | Key Vault | Secret Manager |

Diferències que enganyen:

- A **Azure**, els permisos s'hereten cap avall: un rol a la subscripció val per a tot el que hi ha a dins.
- A **Google**, el mateix, i les claus de compte de servei són fitxers JSON que s'obliden a tot arreu.
- A **AWS**, el grup de seguretat no té regles de «no». Si n'hi ha una que permet, permet.

## Eines per revisar

| Eina | Què fa |
| --- | --- |
| **Prowler** | Centenars de comprovacions, a diversos núvols. Lliure |
| **Trivy**, **Checkov** | Revisen la recepta **abans** de crear res |
| La del proveïdor | Security Hub, Defender for Cloud, Security Command Center |
| **CIS Benchmarks** | La llista de referència |

El nostre `audita.py` té vuit comprovacions i cent línies: serveix per **entendre** què fan aquestes.

## Europa i les dades

- Tria una **regió europea**, i comprova on van les còpies i el suport.
- Cal un **contracte d'encarregat del tractament** (RGPD, art. 28). Els grans el porten a les condicions: s'ha de llegir.
- Regió europea no vol dir empresa europea: una llei del país del proveïdor hi pot arribar. Per a dades molt delicades, xifra amb **claus que ells no tinguin**, o tria un proveïdor europeu.
- Al sector públic, que tingui la certificació **ENS** del nivell que toca.

## Sortir-ne

Des del setembre de 2025, el **Reglament europeu de dades** (*Data Act*) obliga els proveïdors a facilitar el canvi i a eliminar els costos de sortida per canviar de proveïdor (a partir del 12 de gener de 2027). Però el que costa de debò no és treure les dades: és refer el que has construït amb peces que **només existeixen allà**.

| Fàcil de moure | Difícil |
| --- | --- |
| Contenidors, PostgreSQL, fitxers | Funcions, cues i bases de dades pròpies del proveïdor |

No és dolent fer servir les segones. És dolent fer-ho **sense saber-ho**.

## Quan no cal núvol

| Millor núvol | Millor a casa |
| --- | --- |
| Càrrega que puja i baixa | Càrrega plana, tot l'any |
| Un web per a tot el món | Fitxers grans dins de l'oficina |
| Ningú per fer guàrdies | Equip i coneixement ja pagats |
| Còpia **fora** de l'edifici | Internet dolent |

La majoria acaba amb una mica de tot.

## Comprova què has après

??? question "El teu centre té un Proxmox amb 128 GB que va sobrat. Un company vol passar els laboratoris al núvol. Què li preguntes?"
    Què s'arregla que ara falli, què costarà cada mes, qui vigilarà la factura i els comptes dels alumnes, i què passa si s'acaba el crèdit a mig curs.

??? question "Per què revisar la recepta abans i no només el núvol després?"
    Perquè un error a la recepta es repeteix cada vegada que s'executa. Arreglar-lo a la consola dura fins al pròxim desplegament.
