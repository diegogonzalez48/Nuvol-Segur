# L1 · El laboratori

!!! abstract "En 1 minut"
    Dos terminals: en un, el núvol simulat. A l'altre, tu.

## Instal·lar

```bash
git clone https://github.com/diegogonzalez48/Nuvol-Segur && cd Nuvol-Segur
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r exemples/requirements.txt
```

`--require-hashes` comprova que cada paquet és exactament el que es va provar.

Instal·la també l'**AWS CLI**, versió 2, seguint la [guia oficial](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html).

## Terminal 1: el núvol

```bash
.venv/bin/moto_server -p 5000
```

Tot viu a la memòria: en aturar-lo amb ++ctrl+c++, desapareix. Per començar de zero, atura'l i torna'l a engegar. Gasta uns 250 MB.

## Terminal 2: tu

```bash
export AWS_ENDPOINT_URL=http://127.0.0.1:5000
export AWS_ACCESS_KEY_ID=lab AWS_SECRET_ACCESS_KEY=lab AWS_DEFAULT_REGION=eu-south-2
aws sts get-caller-identity
```

!!! danger "🔒 Mira sempre la primera línia"
    Sense `AWS_ENDPOINT_URL`, l'ordre va al núvol **de debò**. Si tens un compte real configurat en aquest equip, pots tocar-lo sense voler. Per això els exports: amb claus `lab`, el de debò et diria que no.

## Prova-ho

```bash
aws s3 mb s3://prova-del-meu-grup
echo hola > hola.txt && aws s3 cp hola.txt s3://prova-del-meu-grup/
aws s3 ls s3://prova-del-meu-grup/
aws s3 rb --force s3://prova-del-meu-grup
```

## El que el simulador no fa

- **No comprova permisos.** Amb la clau `lab` ho pots fer tot, encara que una política ho negui. Per això a la [L2](l2-permisos.md) hi ha un avaluador a part.
- Les màquines no existeixen: no s'hi pot entrar.
- Alguna resposta pot ser diferent de la real.

Serveix per aprendre ordres, estructura i a **trobar errors**, que és el que fem.

## I si vull un compte de debò?

| | Què donen als comptes nous (novembre de 2026) |
| --- | --- |
| **AWS** | 100 $ de crèdit i fins a 100 més; el pla gratuït dura 6 mesos |
| **Azure** | 200 $ per a 30 dies. *Azure for Students*: 100 $ i sense targeta |
| **Google Cloud** | 300 $ de prova i un nivell gratuït permanent |

Canvien sovint: mira la pàgina oficial. **El curs no ho demana**, i un centre no hauria d'obligar cap alumne a donar una targeta.

Si ho fas: segon factor el primer dia, avís de despesa el segon minut, i cap clau de l'usuari arrel, mai.
