# Sysmon + Wazuh Lab (Fixed Baseline)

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
