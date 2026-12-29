# Lab 2 · La clau publicada

**90 minuts.** Dimarts, 18.40. Arriba un correu: la clau de `ci-desplega` és en un repositori públic des de les 18.00. Aquell usuari **ho podia fer tot**.

## Preparació

Simulador **acabat d'engegar**, i:

```bash
.venv/bin/python exemples/lab2/munta.py
```

## Part A · Atura-ho (10 min)

Quina és **la primera ordre**? Escriu-la abans de continuar.

??? success "Resposta"
    ```bash
    aws iam list-access-keys --user-name ci-desplega
    aws iam update-access-key --user-name ci-desplega --access-key-id AKIA… --status Inactive
    ```

    Desactivar, no esborrar: conserves la prova i es pot desfer. No, el desplegament automàtic no funcionarà. És el que volem.

    N'hi havia **dues**. La segona, qui l'ha creada?

## Part B · Què ha fet? (40 min)

Un intrús amb tot el permís fa dues coses: **assegurar-se de tornar** i **guanyar diners**. Busca-ho:

- [ ] Usuaris: n'hi ha cap que no coneguis? El nom et vol tranquil·litzar.
- [ ] Claus de cada usuari: quantes n'hi ha i de quan són?
- [ ] Rols: **en qui confien**? El vostre compte d'auditoria extern és el `123456789012`.
- [ ] Màquines, a **totes** les regions.

```bash
aws iam list-roles --query 'Roles[].[RoleName,AssumeRolePolicyDocument.Statement[0].Principal.AWS]' --output text
for r in eu-south-2 eu-west-1 us-east-1 us-west-2 ap-southeast-1; do
  echo "== $r"; aws ec2 describe-instances --region $r \
    --query 'Reservations[].Instances[].[InstanceId,InstanceType,State.Name]' --output text
done
```

## Part C · Fora (30 min)

Treu-li totes les portes **sense trencar el que és vostre**: `web-app` ha de continuar funcionant.

```bash
.venv/bin/python exemples/lab2/comprova.py
```

Objectiu: `5 de 5`.

??? success "Què hi havia"
    | Rastre | Què fer |
    | --- | --- |
    | Segona clau a `ci-desplega` | Desactivar-la també |
    | Usuari `aws-support-sync`, amb tot el permís | Desactivar claus i treure la política. AWS no crea usuaris al teu compte |
    | El rol `auditoria` confia en `999988887777` | Tornar a posar el compte bo: `aws iam update-assume-role-policy --role-name auditoria --policy-document file://confia.json` |
    | 3 màquines enormes a `us-east-1` i 3 a `ap-southeast-1` | `aws ec2 terminate-instances --region …`. En un cas real, abans, instantània d'una |

    La més perillosa és la **tercera**: no és un usuari nou ni una clau, i no crida l'atenció. L'intrús podia tornar des del seu compte quan volgués.

## Part D · Després (10 min)

1. Com ho hauries sabut a les 18.05 i no a les 18.40?
2. Com fas que `ci-desplega` no torni a necessitar cap clau?
3. A qui cal avisar?

??? success "Orientacions"
    1. Alarma en crear usuaris o claus, i en engegar màquines fora de la vostra regió ([L6](../l6-diners.md)). I la detecció de secrets al repositori, que ho hauria bloquejat **abans** de publicar.
    2. OIDC des del sistema de desplegament ([L5](../l5-claus.md)), i amb permís només per al que desplega.
    3. Direcció, el proveïdor (per la factura) i, si l'usuari podia llegir dades de persones, mireu [Incidents segurs, L5](https://diegogonzalez48.github.io/Incidents-Segurs/l5-avisar/): sense registre no podreu demostrar que **no** les ha llegit.

!!! note "Per al docent"
    El lab no comprova l'ordre. Demana la llista d'ordres amb l'hora: qui comenci esborrant màquines abans de tallar la clau, les veurà tornar.
