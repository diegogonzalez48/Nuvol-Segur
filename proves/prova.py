"""Prova els laboratoris contra el núvol simulat.  Ús: python proves/prova.py"""
import json, os, pathlib, sys

from moto.server import ThreadedMotoServer
servidor = ThreadedMotoServer(ip_address='127.0.0.1', port=0, verbose=False)
servidor.start()
host, port = servidor.get_host_and_port()
os.environ['AWS_ENDPOINT_URL'] = f'http://{host}:{port}'
arrel = pathlib.Path(__file__).resolve().parent.parent / 'exemples'
sys.path[:0] = [str(arrel), str(arrel / 'permisos')]
import importlib.util
from nuvol import client
from pot import pot


def modul(cami):
    e = importlib.util.spec_from_file_location(cami.replace('/', '_'), arrel / (cami + '.py'))
    m = importlib.util.module_from_spec(e)
    e.loader.exec_module(m)
    return m


n = 0


def be(cond, text):
    global n
    if not cond:
        sys.exit(f'FALLA · {text}')
    n += 1
    print(f'BÉ {n} · {text}')


def fora_regles(ec2):
    for g in ec2.describe_security_groups()['SecurityGroups']:
        for r in g['IpPermissions']:
            if r.get('FromPort') in (22, 5432):
                ec2.revoke_security_group_ingress(GroupId=g['GroupId'], IpPermissions=[r])
                r['IpRanges'] = [{'CidrIp': '10.50.0.0/16'}]
                ec2.authorize_security_group_ingress(GroupId=g['GroupId'], IpPermissions=[r])


web, lim = (json.load(open(arrel / f'permisos/{x}.json', encoding='utf-8')) for x in ('web', 'limits'))
A = 'arn:aws:s3:::'
be(pot([('web', web)], 's3:GetObject', A + 'empresa-lab-web/index.html')[0], 'permisos: el que es permet')
be(not pot([('web', web)], 's3:DeleteObject', A + 'empresa-lab-web/index.html')[0], 'permisos: el que no es diu, no')
be(not pot([('web', web)], 's3:GetObject', A + 'empresa-lab-web')[0], 'permisos: dipòsit i objectes no són el mateix')
be(pot([('lim', lim)], 's3:GetObject', A + 'x/y')[0] and not pot([('lim', lim), ('web', web)], 's3:GetObject', A + 'empresa-lab-nomines/a')[0], 'permisos: el nega guanya')
audita = modul('lab1/audita').audita
modul('lab1/munta').main()
trobats = list(audita())
be(sorted(c for c, _ in trobats) == ['DISC-CLAR', 'IAM-TOT', 'IMDS-V1', 'S3-PUBLIC', 'S3-VERSIONS', 'SENSE-RASTRE', 'XARXA-OBERTA', 'XARXA-OBERTA'], 'lab 1: vuit avisos')
s3, ec2, iam = client('s3'), client('ec2'), client('iam')
s3.delete_bucket_policy(Bucket='empresa-lab-nomines')
s3.put_public_access_block(Bucket='empresa-lab-nomines', PublicAccessBlockConfiguration=dict.fromkeys(('BlockPublicAcls', 'IgnorePublicAcls', 'BlockPublicPolicy', 'RestrictPublicBuckets'), True))
s3.put_bucket_versioning(Bucket='empresa-lab-copies', VersioningConfiguration={'Status': 'Enabled'})
fora_regles(ec2)
for r in ec2.describe_instances()['Reservations']:
    ec2.modify_instance_metadata_options(InstanceId=r['Instances'][0]['InstanceId'], HttpTokens='required')
for v in ec2.describe_volumes()['Volumes']:
    if not v['Encrypted'] and not v['Attachments']:
        ec2.delete_volume(VolumeId=v['VolumeId'])
iam.put_user_policy(UserName='programa-factures', PolicyName='feina', PolicyDocument=json.dumps(web))
s3.create_bucket(Bucket='empresa-lab-rastre', CreateBucketConfiguration={'LocationConstraint': 'eu-south-2'})
s3.put_bucket_versioning(Bucket='empresa-lab-rastre', VersioningConfiguration={'Status': 'Enabled'})
client('cloudtrail').create_trail(Name='tot', S3BucketName='empresa-lab-rastre', IsMultiRegionTrail=True)
resta = list(audita())
be(not resta, f'lab 1: arreglat, cap avís {resta}')

modul('lab2/munta').main()
comprova = modul('lab2/comprova').comprova
be([ok for _, ok in comprova()] == [False] * 4 + [True], "lab 2: d'entrada, tot per fer")
for u in ('ci-desplega', 'aws-support-sync'):
    for k in iam.list_access_keys(UserName=u)['AccessKeyMetadata']:
        iam.update_access_key(UserName=u, AccessKeyId=k['AccessKeyId'], Status='Inactive')
iam.delete_user_policy(UserName='aws-support-sync', PolicyName='sync')
iam.update_assume_role_policy(RoleName='auditoria', PolicyDocument=modul('lab2/munta').confia('123456789012'))
for regio in ('us-east-1', 'ap-southeast-1', 'eu-south-2'):
    e = client('ec2', regio)
    ids = [i['InstanceId'] for r in e.describe_instances()['Reservations'] for i in r['Instances']]
    e.terminate_instances(InstanceIds=ids)
be(all(ok for _, ok in comprova()), 'lab 2: resolt')
os.environ['AWS_ENDPOINT_URL'] = 'https://ec2.eu-south-2.amazonaws.com'
sys.modules.pop('nuvol')
try:
    import nuvol
    be(False, 'es connecta fora')
except SystemExit:
    be(True, 'els guions es neguen a parlar amb un núvol de debò')
servidor.stop()
print(f'{n} de 9')
