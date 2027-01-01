# L2 · Qui pot fer què

!!! abstract "En 1 minut"
    Una política diu **qui**, **què** i **sobre què**. Per defecte, no es pot res. I un «no» explícit guanya sempre.

## Llegir-ne una

```json
--8<-- "exemples/permisos/web.json"
```

| Camp | Vol dir |
| --- | --- |
| `Effect` | `Allow` o `Deny` |
| `Action` | `servei:operació`. Admet `*` |
| `Resource` | L'**ARN**: el nom complet de la cosa |

!!! tip "Dipòsit i contingut són dues coses"
    `arn:aws:s3:::empresa-lab-web` és el **dipòsit** (llistar). `arn:aws:s3:::empresa-lab-web/*` és **el que hi ha a dins** (llegir). És la causa número u de «li he donat permís i no funciona».

## Com es decideix

[![Si algú ho nega, no; si algú ho permet, sí; si ningú no diu res, no](assets/images/com-es-decideix.svg){ width="800" loading=lazy }](assets/images/com-es-decideix.svg)

Practica-ho sense núvol:

```bash
python3 exemples/permisos/pot.py exemples/permisos/web.json s3:DeleteObject arn:aws:s3:::empresa-lab-web/index.html
python3 exemples/permisos/pot.py exemples/permisos/limits.json exemples/permisos/web.json \
  s3:GetObject arn:aws:s3:::empresa-lab-nomines/2027/gener.csv
```

```text
NO  (cap regla ho permet)
NO  (exemples/permisos/limits.json, regla 2: ho nega explícitament)
```

L'avaluador només entén el bàsic: si hi ha condicions, t'ho diu i s'atura. Al núvol de debò, fes servir el simulador de polítiques d'IAM.

## Usuaris, grups i rols

| | Té clau fixa? | Per a |
| --- | --- | --- |
| **Usuari** | Sí | Cada cop menys coses |
| **Grup** | — | Posar permisos a usuaris |
| **Rol** | **No**: credencials que caduquen soles | Persones (amb el directori de l'empresa), màquines i programes |

La idea moderna: **ningú té permisos; se'ls posa** quan els necessita, per una estona.

## Mínim privilegi, de debò

Ningú l'encerta a la primera. El camí realista:

1. Comença amb el que creus que cal.
2. Prova-ho. Afegeix el que falti, **una acció cada vegada**.
3. Al cap de tres mesos, mira **què no s'ha fet servir** (el proveïdor t'ho diu) i treu-ho.

!!! danger "🔒 Permisos que en valen molts més"
    Hi ha accions que semblen petites i porten a tot:

    - `iam:PutUserPolicy`, `iam:AttachRolePolicy`: et pots **donar** el que vulguis.
    - `iam:PassRole` amb `*`: engegues una màquina amb un rol més poderós que tu.
    - `iam:CreateAccessKey` sobre altres usuaris: et fas passar per ells.

    Tracta qui en tingui com un administrador.

## L'usuari arrel

El del correu amb què es va obrir el compte. Ho pot tot i no se li pot prohibir gairebé res.

- [ ] Segon factor físic o passkey. Dos, en llocs diferents.
- [ ] **Cap clau d'accés.**
- [ ] Un correu de l'empresa, no el d'una persona que pot plegar.
- [ ] No es fa servir. Si entra algú, que soni una alarma.

## Comprova què has après

??? question "Una política permet s3:* a tot i una altra nega s3:* a nomines. Puc llegir nomines?"
    No. El nega explícit guanya, sigui on sigui i en l'ordre que sigui.

??? question "Per què un rol és millor que un usuari per a un programa que corre en una màquina?"
    Perquè no hi ha cap clau desada al disc: la màquina rep credencials temporals que es renoven soles.
