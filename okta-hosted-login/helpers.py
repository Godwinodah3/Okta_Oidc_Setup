import asyncio
import json
from okta_jwt_verifier import AccessTokenVerifier, IDTokenVerifier

loop = asyncio.get_event_loop()

def load_config(fname='./client_secrets.json'):
    with open(fname) as f:
        return json.load(f)

config = load_config()
ISSUER = config['issuer']
CLIENT_ID = config['client_id']

def is_access_token_valid(token):
    try:
        # YOUR TOKEN USES api://default → USE IT FIRST
        verifier = AccessTokenVerifier(issuer=ISSUER, audience="api://default")
        loop.run_until_complete(verifier.verify(token))
        print("Access token VALID (aud=api://default)")
        return True
    except Exception as e:
        print(f"Access token INVALID: {e}")
        return False

def is_id_token_valid(token, nonce):
    try:
        verifier = IDTokenVerifier(issuer=ISSUER, client_id=CLIENT_ID, audience=CLIENT_ID)
        loop.run_until_complete(verifier.verify(token, nonce=nonce))
        print("ID token VALID")
        return True
    except Exception as e:
        print(f"ID token INVALID: {e}")
        return False
