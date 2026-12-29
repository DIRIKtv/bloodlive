# Security

## Reporting a problem

Please report security problems privately, with
[**Report a vulnerability**](https://github.com/DIRIKtv/bloodlive/security/advisories/new) on this
repository's Security tab, and not in a public issue. Say what happens, how to make it happen, and which
version and system you use. Leave out your own playlist address and login.

Fixes go into the next release. Only the [latest release](https://github.com/DIRIKtv/bloodlive/releases/latest)
gets them.

## Good to know

- Logins are stored unencrypted in `settings.json`, in backups and in a shared settings folder. The
  [README](README.md#your-data) says where, and what BloodLive sends to whom.
- Stream addresses usually hold a login. Treat them like a password.
- Updates inside the app are checked against the checksums published with the release. The programs are not
  signed.
