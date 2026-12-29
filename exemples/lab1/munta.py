#!/usr/bin/env python3
"""Munta l'empresa del lab 1, amb vuit errors a posta.  Ús: munta.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from nuvol import REGIO, client


def main():
    s3, ec2, iam = client('s3'), client('ec2'), client('iam')
    lloc = {'LocationConstraint': REGIO}
    for b in ('empresa-lab-web', 'empresa-lab-nomines', 'empresa-lab-copies'):
        s3.create_bucket(Bucket=b, CreateBucketConfiguration=lloc)
        s3.put_public_access_block(Bucket=b, PublicAccessBlockConfiguration=dict.fromkeys(
            ('BlockPublicAcls', 'IgnorePublicAcls', 'BlockPublicPolicy', 'RestrictPublicBuckets'), b != 'empresa-lab-nomines'))
    s3.put_object(Bucket='empresa-lab-nomines', Key='2027/gener.csv', Body=b'nom,import\nexemple,0\n')
    s3.put_bucket_policy(Bucket='empresa-lab-nomines', Policy=json.dumps({'Version': '2012-10-17', 'Statement': [
        {'Effect': 'Allow', 'Principal': '*', 'Action': 's3:GetObject', 'Resource': 'arn:aws:s3:::empresa-lab-nomines/*'}]}))
    for b in ('empresa-lab-web', 'empresa-lab-nomines'):
        s3.put_bucket_versioning(Bucket=b, VersioningConfiguration={'Status': 'Enabled'})
    vpc = ec2.create_vpc(CidrBlock='10.50.0.0/16')['Vpc']['VpcId']
    sub = ec2.create_subnet(VpcId=vpc, CidrBlock='10.50.1.0/24')['Subnet']['SubnetId']

    def grup(nom, *regles):
        g = ec2.create_security_group(GroupName=nom, Description=nom, VpcId=vpc)['GroupId']
        ec2.authorize_security_group_ingress(GroupId=g, IpPermissions=[
            {'IpProtocol': 'tcp', 'FromPort': p, 'ToPort': p, 'IpRanges': [{'CidrIp': c}]} for p, c in regles])
        return g

    web, bd = grup('web', (443, '0.0.0.0/0'), (22, '0.0.0.0/0')), grup('bd', (5432, '0.0.0.0/0'))
    ami = ec2.describe_images()['Images'][0]['ImageId']
    for nom, g, imds in (('web01', web, 'optional'), ('bd01', bd, 'required')):
        ec2.run_instances(ImageId=ami, MinCount=1, MaxCount=1, InstanceType='t3.micro', SubnetId=sub, SecurityGroupIds=[g],
                          MetadataOptions={'HttpTokens': imds, 'HttpEndpoint': 'enabled'},
                          TagSpecifications=[{'ResourceType': 'instance', 'Tags': [{'Key': 'Name', 'Value': nom}]}])
    for nom, xifrat in (('dades-web', True), ('dades-bd', False)):
        ec2.create_volume(AvailabilityZone=REGIO + 'a', Size=20, Encrypted=xifrat, TagSpecifications=[
            {'ResourceType': 'volume', 'Tags': [{'Key': 'Name', 'Value': nom}]}])
    for u, accio, recurs in (('laia', 's3:GetObject', 'arn:aws:s3:::empresa-lab-web/*'), ('programa-factures', '*', '*')):
        iam.create_user(UserName=u)
        iam.put_user_policy(UserName=u, PolicyName='feina', PolicyDocument=json.dumps(
            {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': accio, 'Resource': recurs}]}))
        iam.create_access_key(UserName=u)


if __name__ == '__main__':
    main()
    print('Muntat: 3 dipòsits, 2 màquines, 2 discos i 2 usuaris')
