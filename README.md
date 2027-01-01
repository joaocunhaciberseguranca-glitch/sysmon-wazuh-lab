# `sysmon-wazuh-lab` — Validated Sysmon v15 & Wazuh EventChannel Baseline (`v1.0.0`)

[![CI](https://github.com/joaocunhaciberseguranca-glitch/sysmon-wazuh-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/joaocunhaciberseguranca-glitch/sysmon-wazuh-lab/actions/workflows/ci.yml)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/19139/badge)](https://www.bestpractices.dev/projects/19139)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

> **Governance & Docs:** [SECURITY.md](./SECURITY.md) · [CHANGELOG.md](./CHANGELOG.md) · [CONTRIBUTING.md](./CONTRIBUTING.md)

> **Note:** Do NOT commit `Sysmon.exe` / `Sysmon64.exe` binaries to GitHub. Download them directly from Microsoft Sysinternals: https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon

## Fixes Applied vs. Original Draft
1. Moved **all** rule tags (`ProcessCreate`, `FileCreateTime`, `DriverLoad`, `ProcessAccess`, `FileCreate`) **inside** `<EventFiltering>...</EventFiltering>` so Sysmon accepts and enforces them.
2. Corrected Event IDs in comments:
   - `ProcessCreate` → Event ID **1**
   - `FileCreateTime` → Event ID **2** (not 11)
   - `DriverLoad` → Event ID **6** (not 20)
   - `ProcessAccess` → Event ID **10** (not 21 — now targets `\lsass.exe` for credential access visibility)
   - `FileCreate` → Event ID **11** (new files written to drives `E:\`–`H:\`)
3. Removed hardcoded IP (`<WAZUH_MANAGER_IP>` placeholder) and aligned `dlp_events.json` in `ossec_sysmon_snippet.conf`.

## Quick Test Commands (Windows Admin PowerShell)
```powershell
# Install Sysmon with this config
.\Sysmon64.exe -accepteula -i .\sysmon-config.xml

# Or update an already installed Sysmon
.\Sysmon64.exe -c .\sysmon-config.xml

# Inspect active config
.\Sysmon64.exe -c

# Check recent events in PowerShell (Event IDs 1, 10, 11)
Get-WinEvent -LogName "Microsoft-Windows-Sysmon/Operational" -MaxEvents 10 | Select-Object TimeCreated, Id, Message
```

## Part of the Aegis Open-Source Cyber Defense Suite
- **[aegis-open](https://github.com/joaocunhaciberseguranca-glitch/aegis-open):** Automatically verifies Sysmon presence (`WIN-SYS-01`), correlates Wazuh alerts in `aegis-open ndr`, uses Sysmon Event IDs `1`, `19`, `20`, `21` alongside `aegis-open hunt`, and audits this repository in CI.
- **[endpoint-usb-dlp](https://github.com/joaocunhaciberseguranca-glitch/endpoint-usb-dlp)**, **[soc-shield](https://github.com/joaocunhaciberseguranca-glitch/soc-shield)** & **[aegis-ioc-portal](https://github.com/joaocunhaciberseguranca-glitch/aegis-ioc-portal):** Companion DLP, privacy-preserving triage, and firewall containment modules.
