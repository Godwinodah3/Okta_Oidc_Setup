# JWT Inspection: OIDC Tokens from Okta (Flask POC)

  
 **Purpose**: Analyze and validate `access_token` and `id_token` issued by **Okta** during OIDC login with MFA.
---

## 1. Token Overview

| Token | Purpose | Audience (`aud`) | Contains User Info? |
|-------|--------|------------------|---------------------|
| **`access_token`** | Call APIs | `api://default` | No |
| **`id_token`** | Authenticate user | `0oaxzn6u4dM0ZelIF697` | Yes |

---

## 2. Access Token (Decoded)

```json
{
  "aud": "api://default",
  "iss": "https://<org>.okta.com/oauth2/default",
  "sub": "user@domain.com",
  "cid": "0oaxzn6u4dM0ZelIF697",
  "uid": "00u<REDACTED>",
  "scp": ["openid", "email", "profile"],
  "auth_time": 1764795621,
  "iat": 1764796504,
  "exp": 1764800104,
  "jti": "AT.<REDACTED>"
}

## 3. ID Token (Decoded)
{
  "sub": "00u<REDACTED>",
  "name": "odah Godwin",
  "email": "user@domain.com",
  "preferred_username": "user@domain.com",
  "nonce": "SampleNonce",
  "amr": ["mfa", "otp", "pwd", "okta_verify"],
  "auth_time": 1764795621,
  "iat": 1764796504,
  "exp": 1764800104,
  "jti": "ID.<REDACTED>",
  "aud": "0oaxzn6u4dM0ZelIF697",
  "iss": "https://<org>.okta.com/oauth2/default"
}
