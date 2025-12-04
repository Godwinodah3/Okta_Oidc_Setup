This poc implements a secure login flow using:

- **OIDC (OpenID Connect)** for authentication
- **OAuth 2.0 Authorization Code Flow**
- **Multi-Factor Authentication (MFA)** with Okta Verify
- **JWT Token Validation** (issuer, audience, nonce)
- **Zero-trust security model**
- **Okta as IDP
- **Python Flask_Applicaiton as SP

### Flow Summary
```
1. User clicks login → Flask redirects to Okta
2. Okta prompts for username + password + MFA (OTP)
3. Okta returns authorization code
4. Flask exchanges code for tokens (access_token, id_token)
5. Flask validates tokens (iss, aud, nonce)
6. User sees profile: "Welcome, *****"
```

This POC demonstrates the foundational principles of Identity and Access Management:

| A | Question | Implementation |
|---|----------|----------------|
| **Authentication** | Who are you? | Okta login + MFA (OTP) |
| **Authorization** | What can you do? | `@login_required` + token validation |
| **Accounting** | What did you do? | Okta System Logs + `auth_time`, `amr` |

**Authentication** verifies identity. **Authorization** controls access. **Accounting** records activity.

Together, they form the foundation of secure IAM.
