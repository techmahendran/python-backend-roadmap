# 06 — Authentication and security

Authentication answers "who are you?". Authorization answers "what may you do?".

Study password hashing (never store plain-text passwords), access-token expiry,
refresh-token rotation, role-based access control, CORS, rate limiting, HTTPS,
secret management and audit logging.

The snippets below demonstrate concepts. For production, use a maintained
security design, rotate secrets, validate issuer/audience and add revocation or
refresh-token storage where required.
