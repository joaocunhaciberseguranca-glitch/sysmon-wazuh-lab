"""Automated XML schema, rule-nesting, and security hygiene tests for sysmon-wazuh-lab."""

from __future__ import annotations

import unittest
import xml.etree.ElementTree as ET  # nosec B405 - parses trusted local repo configs only
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSysmonAndWazuhConfigs(unittest.TestCase):
    def test_sysmon_config_xml_structure_and_required_rules(self) -> None:
        xml_path = REPO_ROOT / "sysmon-config.xml"
        root = ET.parse(xml_path).getroot()
        self.assertEqual(root.tag, "Sysmon")
        self.assertEqual(root.attrib.get("schemaversion"), "4.81")

        ef = root.find("EventFiltering")
        self.assertIsNotNone(ef, "Missing <EventFiltering> root block")

        rule_tags = {child.tag for rg in ef.findall("RuleGroup") for child in rg}
        expected = {"ProcessCreate", "FileCreateTime", "DriverLoad", "ProcessAccess", "FileCreate"}
        self.assertTrue(expected.issubset(rule_tags), f"Missing Sysmon rule tags: {expected - rule_tags}")

        # Verify LSASS credential access monitoring is present
        lsass_targets = [el.text for el in ef.findall(".//ProcessAccess/TargetImage") if el.text]
        self.assertTrue(any("lsass.exe" in t.lower() for t in lsass_targets))

    def test_wazuh_ossec_snippet_uses_placeholder_ip_aes_and_sysmon_channel(self) -> None:
        conf_path = REPO_ROOT / "ossec_sysmon_snippet.conf"
        root = ET.parse(conf_path).getroot()
        self.assertEqual(root.tag, "ossec_config")

        addr = root.findtext("./client/server/address")
        self.assertEqual(addr, "192.0.2.10", "Must use RFC 5737 documentation placeholder IP")
        crypto = root.findtext("./client/crypto_method")
        self.assertEqual(crypto, "aes")

        locations = {el.text for el in root.findall("./localfile/location") if el.text}
        self.assertIn("Microsoft-Windows-Sysmon/Operational", locations)
        self.assertIn(r"C:\DLP\logs\dlp_events.json", locations)

    def test_no_executables_bundled_in_repository(self) -> None:
        binaries = [p.name for p in REPO_ROOT.rglob("*") if p.suffix.lower() in {".exe", ".dll", ".sys"}]
        self.assertEqual(binaries, [], f"Executables must never be committed: {binaries}")


if __name__ == "__main__":
    unittest.main()
