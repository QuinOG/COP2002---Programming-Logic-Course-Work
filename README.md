<div align="center">

# COP2002 Programming Logic Coursework

**Python 3 exercises and study tools from COP2002 (Fall 2024), covering CLI scripting, file I/O, OOP, and desktop GUIs.**

![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![PySimpleGUI](https://img.shields.io/badge/GUI-PySimpleGUI-4B5563?style=flat-square)
![Course](https://img.shields.io/badge/Course-COP2002_Fall_2024-1E293B?style=flat-square)

[Scripts](#scripts) · [Run locally](#run-locally)

</div>

---

This repository contains 11 Python scripts written by Quinlan Davis for COP2002 (Programming Logic, Fall 2024). The exercises progress from variables and conditionals to MAC address OUI lookup tools, file processing, an object-oriented port and protocol quiz, and a `PySimpleGUI` desktop study app.

## Scripts

### CLI exercises and projects (Python standard library only)

| File | Topic | What it does |
| --- | --- | --- |
| `exercise2.py` | Variables and arithmetic | Prints student info and evaluates `+`, `-`, `*`, `/`, and `%` on `x = 28` and `y = 37`. |
| `exercise3.py` | Conditionals | MAC Manufacturer Identifier v1. Looks up 6 hardcoded OUI prefixes (Oracle, Intel, Microsoft, Apple, Huawei, Cisco). |
| `exercise4.py` | Tax brackets and error handling | 2024 Python Income Tax Calculator across 7 flat-rate tiers (10% to 37%) with `ValueError` handling. |
| `exercise5.py` | Loops | MAC Manufacturer Identifier v2. Repeats OUI lookups in a `while` loop with yes or no continuation prompts. |
| `exercise7.py` | Functions and parallel lists | MAC Manufacturer Identifier v3. Accepts 6-digit or 12-digit colon-delimited MAC addresses and matches against 30 OUI prefixes. |
| `exercise8.py` | File I/O | Reads full MAC addresses from a user-specified input file and writes uppercase 8-character OUI prefixes to an output file. |
| `test.py` | File I/O variant | Strips `:` and `-` delimiters, extracts 6-character OUI prefixes, and handles `FileNotFoundError`. |
| `projectV2.py` | OOP quiz game | Menu-driven `PortProtocolQuiz` CLI quiz covering 19 common ports and protocols (FTP, SSH, Telnet, SMTP, DNS, DHCP, HTTP, POP3, NetBIOS, IMAP, SNMP, LDAP, HTTPS, SMB, RDP). |

### Desktop GUI scripts (`PySimpleGUI`)

| File | Topic | What it does |
| --- | --- | --- |
| `projectOneGUI.py` | Desktop study game | Port and Protocol Study Game 2.0 with Ports mode, Protocols mode, answer streak tracking, and a Light or Dark theme toggle. |
| `light-dark.py` | Theme toggling | Standalone `PySimpleGUI` window toggling between `DefaultNoMoreNagging` and `DarkBlack` themes. |
| `themebrowser` | Theme previewer | Extensionless Python script displaying a listbox to preview built-in `PySimpleGUI` themes. |

## Run locally

### CLI scripts

All CLI scripts run with Python 3 and require no third-party packages:

```bash
git clone https://github.com/QuinOG/COP2002---Programming-Logic-Course-Work.git
cd COP2002---Programming-Logic-Course-Work
python projectV2.py
```

Replace `projectV2.py` with any CLI script listed above.

### GUI scripts

Install a `PySimpleGUI` package before running `projectOneGUI.py`, `light-dark.py`, or `themebrowser`:

```bash
pip install PySimpleGUI-4-foss
python projectOneGUI.py
```

> [!NOTE]
> `PySimpleGUI` v5 changed its licensing and distribution model. `PySimpleGUI-4-foss` provides a compatible drop-in for these v4-era coursework scripts.
