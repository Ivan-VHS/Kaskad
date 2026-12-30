# Windows release trust

Kaskad's Windows release workflow can Authenticode-sign both `Kaskad-Workbench.exe` and the Inno Setup installer. GitHub artifact provenance attestations already cover the Windows package; this change retains that flow.

## Configure publisher signing

Create repository Actions secrets:

- `WINDOWS_SIGNING_CERT_BASE64`: Base64-encoded PFX containing a trusted code-signing certificate and private key.
- `WINDOWS_SIGNING_CERT_PASSWORD`: PFX password.

Optional Actions variable: `WINDOWS_SIGNING_TIMESTAMP_URL` (default `http://timestamp.digicert.com`).

Generate the Base64 value locally:

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes(".\publisher.pfx"))
```

Add the values under **Settings → Secrets and variables → Actions**. Never commit the certificate or password. Signing is limited to tagged release builds.

The application executable is signed before the release package manifest and ZIP are generated. The installer is signed immediately after Inno Setup compiles it and before its SHA-256 sidecar is created. The signing helper validates certificate lifetime and Code Signing EKU, temporarily imports the PFX into the current-user certificate store, signs with SHA-256 and an RFC 3161 timestamp, verifies the signature, then removes temporary certificate material. With no secrets, the files remain unsigned.

## Verify downloaded files

After extracting the package:

```powershell
Get-AuthenticodeSignature .\Kaskad-Workbench.exe | Format-List Status, StatusMessage, SignerCertificate
Get-AuthenticodeSignature .\Kaskad-Workbench-0.2.0-Setup-x64.exe | Format-List Status, StatusMessage, SignerCertificate
```

Verify the ZIP's GitHub attestation:

```powershell
gh attestation verify .\ivhs-kaskad-workbench-windows-x64.zip -R Ivan-VHS/Kaskad
```

A signature identifies the publisher and protects file integrity; provenance links the package to a repository and build workflow. Neither is an antivirus verdict, disables SmartScreen, nor guarantees that a new download has established reputation.
