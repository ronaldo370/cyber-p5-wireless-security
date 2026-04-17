# 📶 Project 5 — Wireless Network Security Simulation

> **SkillInfyTech IT Solutions | Cybersecurity Internship**

## 📌 Overview

This project provides a cryptographic simulation of wireless security protocols (WPA2 and WEP). It demonstrates the high-level logic behind the **WPA2 4-Way Handshake** and the critical failures of the **WEP (Wired Equivalent Privacy)** protocol, specifically its IV reuse vulnerability.

Due to lab environment constraints, this project uses a native Python simulation to ensure reliable educational outcomes without specialized hardware.

## 📸 Visual Documentation

### Wireless Security Simulation
A terminal-based cryptographic simulation of the WPA2 handshake and WEP vulnerabilities.
![Wireless Simulation](static/screenshots/simulation.png)

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| **Python 3.14** | Simulation logic and cryptographic modeling |
| **Cryptography (Concepts)** | Modeling RC4 and nonce exchanges |

## 📁 Project Structure

```
project5-wireless-security/
├── README.md                  # This file
├── .gitignore
├── p5_wifi_simulation.py      # The wireless simulation script
├── lab/
│   └── p5_sim_logs.txt        # Execution logs of the simulation
└── reports/
    └── project5_wireless_security.md  # Final assessment report
```

## 🚀 How to Run

### Step 1: Run the Simulation
```bash
python p5_wifi_simulation.py
```
Observe the console output for a step-by-step walkthrough of how these wireless attacks work.

## 📊 Key Concepts Covered
- **WPA2 4-Way Handshake**: The process of deriving shared keys between an AP and a Client. 
- **Offline Dictionary Attack**: Why capturing a handshake allows attackers to brute-force the WPA2 PSK (Pre-Shared Key).
- **WEP IV Reuse**: The 24-bit Initialization Vector (IV) limitation that makes WEP trivial to crack.
- **WPA3**: Modern enhancements like SAE (Simultaneous Authentication of Equals) that defend against dictionary attacks.

## 📄 License
This project is part of the SkillInfyTech IT Solutions Cybersecurity Internship Program.
