# A · Full de referència

## Variables del laboratori

```bash
export AWS_ENDPOINT_URL=http://127.0.0.1:5000
export AWS_ACCESS_KEY_ID=lab AWS_SECRET_ACCESS_KEY=lab AWS_DEFAULT_REGION=eu-south-2
```

## Qui soc i què hi ha

| Vull… | Ordre |
| --- | --- |
| Saber amb qui soc connectat | `aws sts get-caller-identity` |
| Usuaris, rols | `aws iam list-users` · `aws iam list-roles` |
| Dipòsits | `aws s3 ls` |
| Màquines d'una regió | `aws ec2 describe-instances --region R` |
| Filtrar la sortida | `--query '…' --output text` |

## Clau filtrada: els primers deu minuts

1. **Desactivar** la clau. Mirar si n'hi ha una altra.
2. Usuaris, claus, rols i en qui confien.
3. Màquines a **totes** les regions.
4. Dipòsits públics nous.
5. El registre continua engegat?
6. Avisar i apuntar-ho tot.

## Primer dia d'un compte nou

- [ ] Segon factor a l'arrel, i cap clau
- [ ] Avís de despesa a dues persones
- [ ] Registre a totes les regions
- [ ] Bloqueig d'accés públic a tot el compte
- [ ] Regions que no fem servir, prohibides
- [ ] Persones, amb el directori de l'empresa
- [ ] Etiquetes obligatòries
