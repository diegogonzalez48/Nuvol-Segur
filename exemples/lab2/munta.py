#!/usr/bin/env python3
"""Lab 2: la clau de «ci-desplega» s'ha publicat i algú l'ha feta servir. Deixa els rastres.  Ús: munta.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from nuvol import client


def politica(accio, recurs='*'):
    return json.dumps({'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': accio, 'Resource': recurs}]})


def confia(compte):
    return json.dumps({'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Principal': {'AWS': f'arn:aws:iam::{compte}:root'}, 'Action': 'sts:AssumeRole'}]})


def main():
    iam = client('iam')
    iam.create_user(UserName='web-app')
    iam.put_user_policy(UserName='web-app', PolicyName='feina', PolicyDocument=politica('s3:GetObject', 'arn:aws:s3:::empresa-lab-web/*'))
    iam.create_access_key(UserName='web-app')
    iam.create_user(UserName='ci-desplega')
    iam.put_user_policy(UserName='ci-desplega', PolicyName='feina', PolicyDocument=politica('*'))
    clau = iam.create_access_key(UserName='ci-desplega')['AccessKey']['AccessKeyId']
    iam.create_role(RoleName='auditoria', AssumeRolePolicyDocument=confia('123456789012'))
    # ---- a partir d'aquí, l'intrús
    iam.create_access_key(UserName='ci-desplega')
    iam.create_user(UserName='aws-support-sync')
    iam.put_user_policy(UserName='aws-support-sync', PolicyName='sync', PolicyDocument=politica('*'))
    iam.create_access_key(UserName='aws-support-sync')
    iam.update_assume_role_policy(RoleName='auditoria', PolicyDocument=confia('999988887777'))
    for regio in ('us-east-1', 'ap-southeast-1'):
        ec2 = client('ec2', regio)
        ec2.run_instances(ImageId=ec2.describe_images()['Images'][0]['ImageId'], MinCount=3, MaxCount=3, InstanceType='c5.24xlarge')
    return clau


if __name__ == '__main__':
    print(f"Avís rebut: la clau {main()} de l'usuari ci-desplega és en un repositori públic.")
