# MalwareHunter-DFIR

An automated Digital Forensics and Incident Response (DFIR)
framework for malware investigations, evidence analysis,
threat detection, and cybersecurity research.

## Project Overview

MalwareHunter-DFIR provides a modular approach to learning
and automating malware investigations using Python.

## Current Capabilities

- SHA-256 evidence hashing
- 14 malware investigation starter labs
- Synthetic forensic evidence analysis
- Rule-based detection
- Automated HTML reporting
- Automated unit testing
- GitHub Actions continuous integration

## Investigation Curriculum

| Lab | Subject |
|---|---|
| 01 | Incident Response |
| 02 | Malware Persistence |
| 03 | Running Malware |
| 04 | Malware Remnants |
| 05 | Windows Registry Forensics |
| 06 | Registry Forensic Tools |
| 07 | Registry Network Evidence |
| 08 | Trojan Defense Investigation |
| 09 | Malware Sandboxing |
| 10 | Fuzzy Malware Matching |
| 11 | WMI Malware |
| 12 | Mimikatz Detection |
| 13 | Impacket Smbexec Detection |
| 14 | Impacket Atexec Detection |

## Requirements

- Python 3.12
- Git

## Quick Start

```bash
git clone https://github.com/walterivy/MalwareHunter-DFIR_updated.git
cd MalwareHunter-DFIR_updated
python build_dfir.py
```

## Run All Investigations

```bash
python dfir_starter.py --all --report html
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Development Roadmap

- [x] Evidence inventory and hashing
- [x] Starter investigation framework
- [x] 14 educational labs
- [x] Automated unit testing
- [x] HTML reporting
- [x] GitHub Actions configuration
- [ ] Zeek network analysis
- [ ] YARA integration
- [ ] Sigma detection
- [ ] CAPA integration
- [ ] Volatility memory forensics
- [ ] Windows registry parsing
- [ ] MITRE ATT&CK correlation
- [ ] Interactive dashboard
- [ ] Docker deployment

## Project Status

Active development. Educational prototype using synthetic
forensic evidence. Not yet validated for production use.

## Authorized Use

This project is intended for cybersecurity education,
authorized forensic investigations, defensive security,
and academic research.

## Author

Walter Ivy

Cybersecurity Researcher | Malware Analysis & Reverse Engineering | PhD Student in Cyber Operations

## License

MIT License

