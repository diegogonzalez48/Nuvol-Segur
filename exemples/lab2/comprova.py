#!/usr/bin/env python3
"""Comprova si has fet fora l'intrús sense trencar res.  Ús: comprova.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from nuvol import client

REGIONS = ('eu-south-2', 'eu-west-1', 'us-east-1', 'us-west-2', 'ap-southeast-1')


def actives(iam, u):
    return [k['AccessKeyId'] for k in iam.list_access_keys(UserName=u)['AccessKeyMetadata'] if k['Status'] == 'Active']


def comprova():
    iam = client('iam')
    usuaris = {u['UserName'] for u in iam.list_users()['Users']}
    rols = {r['RoleName']: json.dumps(r['AssumeRolePolicyDocument']) for r in iam.list_roles()['Roles']}
    vives = [r for r in REGIONS for x in client('ec2', r).describe_instances()['Reservations'] for i in x['Instances'] if i['State']['Name'] in ('running', 'pending')]
    yield 'ci-desplega no té cap clau activa (ni la filtrada ni la de l\'intrús)', 'ci-desplega' not in usuaris or not actives(iam, 'ci-desplega')
    yield "l'usuari de l'intrús no pot fer res", 'aws-support-sync' not in usuaris or not (actives(iam, 'aws-support-sync') or iam.list_user_policies(UserName='aws-support-sync')['PolicyNames'])
    yield 'cap rol confia en el compte 999988887777', not any('999988887777' in d for d in rols.values())
    yield 'cap màquina engegada, a cap regió', not vives
    yield 'web-app continua funcionant (no has apagat el que era bo)', 'web-app' in usuaris and len(actives(iam, 'web-app')) == 1 and 'feina' in iam.list_user_policies(UserName='web-app')['PolicyNames']


if __name__ == '__main__':
    r = list(comprova())
    for text, ok in r:
        print(f"{'BÉ' if ok else 'NO'}   {text}")
    print(f'{sum(ok for _, ok in r)} de {len(r)}')
    sys.exit(not all(ok for _, ok in r))
