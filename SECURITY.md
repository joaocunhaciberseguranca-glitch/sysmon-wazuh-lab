# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| `1.0.x` (`main`) | Yes |

## Reporting a Vulnerability (Coordinated Vulnerability Disclosure)

Please **do not** report security issues in public GitHub issues.

1. Use **GitHub Private Vulnerability Reporting** on this repository (`Security` tab -> `Report a vulnerability`):
   https://github.com/joaocunhaciberseguranca-glitch/sysmon-wazuh-lab/security/advisories/new
2. Describe the misconfiguration, blind spot, or bypass scenario and steps to reproduce.

### Response Targets
- **Initial acknowledgement:** within **72 hours**
- **Triage & fix timeline:** high-impact detection bypasses or misconfigurations within **14 days**; other issues within **60 days**

## Security Hygiene Rules
- **No Executables Committed:** Official `Sysmon64.exe` binaries must be downloaded directly from Microsoft Sysinternals over HTTPS — never bundled in this repository.
- **No Production Secrets or IPs:** Configuration snippets strictly use RFC 5737 documentation placeholders (`192.0.2.10`) and enforce `crypto_method=aes`.
