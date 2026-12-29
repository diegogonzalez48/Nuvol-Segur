"""Connexió amb el núvol simulat. Es nega a parlar amb cap altre lloc: aquí no s'ha de poder gastar ni un cèntim."""
import os, sys, urllib.parse
import boto3

URL = os.environ.get('AWS_ENDPOINT_URL', 'http://127.0.0.1:5000')
REGIO = 'eu-south-2'
if urllib.parse.urlsplit(URL).hostname not in ('127.0.0.1', 'localhost'):
    sys.exit(f'{URL} no és el laboratori. No hi vaig.')


def client(servei, regio=REGIO):
    return boto3.client(servei, region_name=regio, endpoint_url=URL, aws_access_key_id='lab', aws_secret_access_key='lab')
