# Contributing to `sysmon-wazuh-lab`

Contributions, Sysmon rule refinements, and Wazuh snippet improvements are welcome via GitHub Issues and Pull Requests.

## Pull Request Process
1. Fork the repository and create a branch from `main`.
2. Ensure all XML files remain well-formed and keep all Sysmon rules inside `<EventFiltering>...</EventFiltering>`.
3. Add or update automated validation tests in `tests/test_configs.py` and run:
   ```powershell
   python -m unittest discover -s tests -v
   ```
4. Never commit executable binaries (`Sysmon.exe` / `Sysmon64.exe`), real internal IP addresses, or credentials.

## Requirements for Acceptable Contributions
- All automated XML/config unit tests and `aegis-open` white-box security checks in GitHub Actions CI must pass.
- All documentation and rule comments must be in English and cite accurate Sysmon Event IDs.
