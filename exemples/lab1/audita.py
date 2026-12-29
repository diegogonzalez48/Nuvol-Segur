#!/usr/bin/env python3
"""Busca errors habituals. Només llegeix.  Ús: audita.py     Codi de sortida: 0 cap, 1 n'hi ha."""
import json, pathlib, sys
from botocore.exceptions import ClientError
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from nuvol import client

ADMIN = {22: 'SSH', 3389: 'RDP', 5432: 'PostgreSQL', 3306: 'MariaDB', 1433: 'SQL Server', 6379: 'Redis'}


def llista(x):
    return x if isinstance(x, list) else [x]


def nom(x):
    return next((t['Value'] for t in x.get('Tags', []) if t['Key'] == 'Name'), '(sense nom)')


def audita():
    s3, ec2, iam = client('s3'), client('ec2'), client('iam')
    for b in (b['Name'] for b in s3.list_buckets()['Buckets']):
        try:
            pol = json.loads(s3.get_bucket_policy(Bucket=b)['Policy'])
        except ClientError:
            pol = {'Statement': []}
        try:
            blocat = all(s3.get_public_access_block(Bucket=b)['PublicAccessBlockConfiguration'].values())
        except ClientError:
            blocat = False
        if not blocat and any(s['Effect'] == 'Allow' and s.get('Principal') in ('*', {'AWS': '*'}) for s in llista(pol['Statement'])):
            yield 'S3-PUBLIC', f'{b}: el pot llegir tot internet'
        if s3.get_bucket_versioning(Bucket=b).get('Status') != 'Enabled':
            yield 'S3-VERSIONS', f'{b}: sense versions, un esborrat no té tornada'
    for g in ec2.describe_security_groups()['SecurityGroups']:
        for r in g['IpPermissions']:
            obert = any(x['CidrIp'] == '0.0.0.0/0' for x in r.get('IpRanges', [])) or any(x['CidrIpv6'] == '::/0' for x in r.get('Ipv6Ranges', []))
            for port, servei in ADMIN.items():
                if obert and (r['IpProtocol'] == '-1' or r.get('FromPort', 0) <= port <= r.get('ToPort', 65535)):
                    yield 'XARXA-OBERTA', f"grup {g['GroupName']}: {servei} ({port}) obert a tothom"
    for i in (i for r in ec2.describe_instances()['Reservations'] for i in r['Instances'] if i['State']['Name'] != 'terminated'):
        if i.get('MetadataOptions', {}).get('HttpTokens') != 'required':
            yield 'IMDS-V1', f'{nom(i)}: les credencials es poden robar amb una petició enganyosa'
    for v in ec2.describe_volumes()['Volumes']:
        if not v['Encrypted'] and not v['Attachments']:
            yield 'DISC-CLAR', f'{nom(v)}: disc sense xifrar'
    for u in (u['UserName'] for u in iam.list_users()['Users']):
        for p in iam.list_user_policies(UserName=u)['PolicyNames']:
            for s in llista(iam.get_user_policy(UserName=u, PolicyName=p)['PolicyDocument']['Statement']):
                if s['Effect'] == 'Allow' and '*' in llista(s.get('Action', [])) and '*' in llista(s.get('Resource', [])):
                    yield 'IAM-TOT', f'{u}: ho pot fer absolutament tot'
    if not any(t.get('IsMultiRegionTrail') for t in client('cloudtrail').describe_trails()['trailList']):
        yield 'SENSE-RASTRE', "cap CloudTrail per a totes les regions: després d'un atac no sabràs què han fet"


if __name__ == '__main__':
    trobats = list(audita())
    for codi, text in trobats:
        print(f'{codi:<13} {text}')
    print(f'{len(trobats)} avisos')
    sys.exit(bool(trobats))
