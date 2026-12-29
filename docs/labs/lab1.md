# Lab 1 · Vuit errors

**2 hores, en parelles.** Una empresa petita s'ha muntat el núvol tota sola. Funciona. Hi ha **vuit errors**.

## Preparació

Amb el simulador engegat i les variables de la [L1](../l1-laboratori.md):

```bash
.venv/bin/python exemples/lab1/munta.py
```

Hi ha 3 dipòsits, 2 màquines, 2 discos i 2 usuaris.

## Part A · Investiga amb l'AWS CLI (60 min)

Sense obrir `munta.py` ni `audita.py`:

```bash
aws s3 ls
aws s3api get-bucket-policy --bucket NOM --output text
aws s3api get-public-access-block --bucket NOM
aws s3api get-bucket-versioning --bucket NOM
aws ec2 describe-security-groups
aws ec2 describe-instances --query 'Reservations[].Instances[].[Tags[0].Value,MetadataOptions.HttpTokens]'
aws ec2 describe-volumes --query 'Volumes[].[Tags[0].Value,Encrypted]'
aws iam list-users
aws iam get-user-policy --user-name NOM --policy-name feina
aws cloudtrail describe-trails
```

| # | Què | On | Què podria passar | Gravetat |
| --- | --- | --- | --- | --- |
| 1 | | | | |

I ara **com un atacant**: sense credencials, només amb `curl`, què pots llegir?

## Part B · Compara (10 min)

```bash
.venv/bin/python exemples/lab1/audita.py
```

## Part C · Arregla-ho (50 min)

Fins que digui `0 avisos`. Però cada arranjament té una pregunta que t'has de fer **abans**.

??? success "Els vuit, i com"
    | Avís | Pregunta abans | Ordre |
    | --- | --- | --- |
    | S3-PUBLIC | Algú el fa servir obert? **Des de quan?** És una bretxa: [cal avisar](https://diegogonzalez48.github.io/Incidents-Segurs/l5-avisar/)? | `aws s3api delete-bucket-policy --bucket empresa-lab-nomines` i activar el bloqueig (a sota) |
    | S3-VERSIONS | Qui paga les versions velles? | `aws s3api put-bucket-versioning --bucket empresa-lab-copies --versioning-configuration Status=Enabled` |
    | XARXA-OBERTA (22) | Per on entrarem ara? | `aws ec2 revoke-security-group-ingress --group-id sg-… --protocol tcp --port 22 --cidr 0.0.0.0/0` |
    | XARXA-OBERTA (5432) | Qui s'hi connecta? | El mateix, i autoritzar **el grup web** (a sota) |
    | IMDS-V1 | L'aplicació és prou nova? | `aws ec2 modify-instance-metadata-options --instance-id i-… --http-tokens required` |
    | DISC-CLAR | Hi ha dades? | No es pot xifrar un disc existent: instantània, còpia xifrada i disc nou. Aquí és buit: `aws ec2 delete-volume --volume-id vol-…` |
    | IAM-TOT | Què fa de debò aquest programa? | `aws iam put-user-policy --user-name programa-factures --policy-name feina --policy-document file://exemples/permisos/web.json` |
    | SENSE-RASTRE | On es desa? | Un dipòsit nou amb versions, i `aws cloudtrail create-trail --name tot --s3-bucket-name empresa-lab-rastre --is-multi-region-trail` |

    ```bash
    aws s3api put-public-access-block --bucket empresa-lab-nomines --public-access-block-configuration \
      BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
    aws ec2 authorize-security-group-ingress --group-id SG-BD --protocol tcp --port 5432 --source-group SG-WEB
    ```

    Torna a fer el `curl` de les nòmines. El simulador **no** aplica els permisos de lectura com el núvol de debò: la comprovació bona aquí és `audita.py`.

## Per pensar

1. Quin arreglaries **primer**, si només tens cinc minuts?
2. Quins tres hauria evitat fer servir una recepta revisada en lloc de la consola?
3. Què **no** mira `audita.py`? Digues-ne tres.

??? success "Orientacions"
    1. El de les nòmines: ja s'està filtrant. Després, la base de dades.
    2. Gairebé tots: Trivy o Checkov marquen aquests vuit abans de crear res.
    3. Segon factor, claus velles, còpies, altres regions, polítiques de grups i rols, contrasenyes, pegats…

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Errors trobats a la part A sense l'auditor | 40 % |
| Gravetat justificada | 20 % |
| `0 avisos`, amb la pregunta prèvia contestada | 30 % |
| Què no mira l'auditor | 10 % |
