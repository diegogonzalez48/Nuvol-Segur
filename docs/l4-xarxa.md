# L4 · La xarxa i les màquines

!!! abstract "En 1 minut"
    El tallafocs del núvol és una llista de «qui pot entrar i per on». El `0.0.0.0/0` és per a la web. Per a la resta, **mai**.

## Les peces

| Al núvol | A l'aula |
| --- | --- |
| VPC | La teva xarxa |
| Subxarxa pública o privada | DMZ o LAN |
| **Grup de seguretat** | Tallafocs de cada màquina |
| Passarel·la NAT | El NAT de l'encaminador |
| VPN o enllaç privat | La VPN entre seus |

El mateix dibuix de tres potes de 0378: balancejador a la pública, aplicació i base de dades a la privada, **sense adreça pública**.

## Grups de seguretat

```bash
aws ec2 describe-security-groups \
  --query "SecurityGroups[?GroupName=='web'].[GroupId,IpPermissions[].FromPort]"
```

Un grup pot autoritzar **un altre grup**, no només adreces. És la manera bona:

```text
grup «web»:  443 des de 0.0.0.0/0
grup «bd»:   5432 des del grup «web»       ← no des d'una adreça
```

Si demà hi ha deu webs, no s'ha de tocar res.

!!! danger "🔒 SSH obert al món"
    Un port 22 amb `0.0.0.0/0` rep intents en minuts. Però obrir-lo només a «la meva adreça de casa» també falla: canvia, i algú acaba posant tothom.

    Millor **no obrir-lo**: entrar per la consola del proveïdor (*Session Manager* a AWS, *Bastion* a Azure, *IAP* a Google). Identitat, segon factor i registre, sense cap port.

## La porta de darrere: les metadades

Tota màquina pot preguntar a `169.254.169.254` qui és, i li dona **les credencials del seu rol**. Si l'aplicació web té una fallada que li fa visitar adreces que tria un altre (**SSRF**), l'atacant li fa visitar aquella.

| | IMDSv1 | IMDSv2 |
| --- | --- | --- |
| Com es demana | Una petició normal | Primer un `PUT` per obtenir un testimoni |
| Un SSRF típic | **Funciona** | No pot fer el `PUT` amb capçaleres |

```bash
aws ec2 modify-instance-metadata-options --instance-id i-… --http-tokens required
```

I que el rol tingui **poc permís**: si tot falla, que el botí sigui petit.

## Màquines que no es cuiden, es canvien

A l'aula arregles el servidor. Al núvol, el normal és tenir una **recepta** ([OpenTofu](https://diegogonzalez48.github.io/OpenTofu-IaC-segura/)), fer-ne un de nou amb els pegats i llençar el vell. Avantatge de seguretat: un intrús que s'hi hagi instal·lat, també se'n va.

## Comprova què has après

??? question "La base de dades té contrasenya forta. Per què no pot ser oberta a internet?"
    Perquè una fallada del programa, sense contrasenya, ja n'hi ha prou. I perquè rebrà intents per sempre. Dues capes: xarxa i credencial.

??? question "Has tret la regla del port 22 i encara hi ha una sessió oberta. Normal?"
    Sí: les connexions ja establertes poden continuar un temps. Si és un intrús, aïlla la màquina amb un grup sense regles i revisa'n les connexions.
