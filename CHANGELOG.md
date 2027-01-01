# Changelog

All notable changes to `sysmon-wazuh-lab` are documented following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2027-01-01
### Added
- Validated Sysmon v15+ XML baseline (`sysmon-config.xml`, schema `4.81`) with properly nested `<EventFiltering>` rules covering `ProcessCreate` (Event ID 1), `FileCreateTime` (Event ID 2), `DriverLoad` (Event ID 6), LSASS `ProcessAccess` (Event ID 10), and removable-drive `FileCreate` (Event ID 11).
- Hardened Wazuh agent snippet (`ossec_sysmon_snippet.conf`) using RFC 5737 placeholder IP (`192.0.2.10`), AES agent encryption, Sysmon `eventchannel` ingestion, `dlp_events.json` integration, and `syscheck` FIM.
- Automated `unittest` validation suite (`tests/test_configs.py`) and `aegis-open` white-box SARIF CI gate.
- Governance documentation (`SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, MIT `LICENSE`).
