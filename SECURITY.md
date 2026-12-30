# Credentials and security reports

The tools simulate local services. Real-model evaluation still uses your own
API credentials and may incur charges. Keep credentials in shell variables or
the ignored local `.env`. `.env.example` is a blank template only.

Do not commit environments, keys, logs containing sensitive information, or
private reports under `.learning/`. Debug logs contain observable model/tool
activity: inspect and redact them before sharing. A live-test opt-in flag is
an accidental-spend guard, not a network or adversarial security sandbox.

If you discover an exposed credential, revoke/rotate it at the provider before
investigating its use. Deleting the latest file does not remove Git history.
Do not open a public issue containing the value. Use GitHub private vulnerability
reporting if available; otherwise request a private reporting channel without
including the secret or exploit details.

The learner branch is not an answer-security boundary. Reference code, fixture
data and history remain public. Local pattern scans can find common credential
formats; they cannot certify that a repository contains no sensitive information.
