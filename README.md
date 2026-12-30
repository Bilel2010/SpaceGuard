# SpaceGuard | Satellite Telemetry Security & Anomaly Detection

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Security](https://img.shields.io/badge/Security-HMAC--SHA256-green)
![Transport](https://img.shields.io/badge/Transport-UDP-orange)
![Machine Learning](https://img.shields.io/badge/ML-Isolation%20Forest-yellow)
![Dashboard](https://img.shields.io/badge/Dashboard-Streamlit-red)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)

## Overview

SpaceGuard is an academic satellite telemetry simulation platform
designed to investigate secure communication, protocol anomalies
and machine learning-based anomaly detection.

The project combines space engineering, cybersecurity,
telecommunications, software testing and artificial intelligence.

Developed at ENET'Com as part of the Space Engineering module.

## Key Features

- Virtual satellite and orbital telemetry simulation
- EPS, TCS, ADCS and OBC telemetry
- JSON-based telemetry protocol inspired by CCSDS principles
- HMAC-SHA256 message authentication
- UDP-based local communication
- Sequence-based replay and duplicate detection
- Communication fault injection
- Automated testing and performance evaluation
- Isolation Forest anomaly detection laboratory
- Interactive Streamlit Mission Control dashboard

## System Architecture

```mermaid
flowchart LR
    A[Virtual Satellite] --> B[JSON Telemetry]
    B --> C[HMAC-SHA256]
    C --> D[Experimental Channel]
    D --> E[Ground Station]
    E --> F[Anomaly Detector]
    F --> G[Mission Control]
    H[Validation Campaign] -.-> D
    I[Independent ML Laboratory] --> G
```

## Satellite Subsystems

| Subsystem | Simulated Parameters |
|---|---|
| EPS | Battery charge, voltage, solar power |
| TCS | Temperature |
| ADCS | Pointing error |
| OBC | Operating mode |

## Communication and Security

SpaceGuard uses a simplified JSON telemetry protocol transported
through UDP localhost or a virtual channel.

HMAC-SHA256 provides message integrity and authentication.
Sequence counters are used to detect missing, repeated and
old messages. Timeout monitoring detects communication interruptions.

The design is inspired by CCSDS 133.0-B Space Packet Protocol
and CCSDS 355.0-B Space Data Link Security principles.

It is not a CCSDS-compliant implementation.

## Fault Injection Scenarios

| Scenario | Expected Primary Event |
|---|---|
| Nominal | No alert |
| Packet loss | GAP |
| Duplication | DUPLICATE |
| Replay / old sequence | OLD_SEQUENCE |
| Message corruption | BAD_HMAC |
| Communication outage | TIMEOUT |

## Experimental Validation

The reference validation campaign consists of six scenarios,
with five repetitions per scenario.

| Metric | Reference Result |
|---|---:|
| Automated tests passed | 28/28 |
| Experimental trials | 30 |
| True positives | 25 |
| True negatives | 5 |
| False positives | 0 |
| False negatives | 0 |
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |

These results apply only to the controlled synthetic scenarios.

## Machine Learning Experiment

Isolation Forest was evaluated independently against
a threshold-based baseline using synthetic communication features.

- 400 normal training windows
- 180 normal test windows
- 60 anomalous test windows

| Metric | Isolation Forest | Threshold Rules |
|---|---:|---:|
| Precision | 87.5% | 100% |
| Recall | 70.0% | 90.0% |
| F1-score | 77.8% | 94.7% |
| False positive rate | 3.3% | 0.0% |

Threshold-based rules performed better on this synthetic dataset.
The ML experiment complements, but does not replace, the
cryptographic security mechanisms.

## Technology Stack

- Python 3.11
- UDP sockets
- HMAC-SHA256
- JSON
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Pytest
- Git

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Bilel2010/SpaceGuard.git
cd SpaceGuard
```

Create the Python environment:

```bash
conda create -n spaceguard-py311 python=3.11 -y
conda activate spaceguard-py311
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-ml.txt
python -m pip install -r requirements-dashboard-v2.txt
```

Run the automated tests:

```bash
python -m pytest -v -s
```

Run the communication simulation:

```bash
python -m spaceguard simulate --scenario corruption --udp
```

Run the validation campaign:

```bash
python -m spaceguard evaluate --repeats 5 --udp
```

Run the machine learning experiment:

```bash
python -m spaceguard ml
```

Launch Mission Control:

```bash
python -m streamlit run dashboard/app.py
```

Open http://localhost:8501 in your browser.

## Repository Structure

- `spaceguard/`: Core simulation and security modules
- `dashboard/`: Mission Control interface
- `tests/`: Automated software tests
- `scenarios/`: Fault injection scenarios
- `reports/`: Experimental results
- `docs/`: Technical documentation
- `jalons/`: Development milestones

## Limitations and Future Work

- Synthetic satellite telemetry
- Local UDP communication, without real RF transmission
- Demonstration-only shared key
- Independent synthetic ML experiment
- No flight qualification or CCSDS certification

Future work includes real satellite telemetry, orbital channel
modelling, secure key management and advanced anomaly detection.

## Authors

- Bilel Abid
- Wissem Ammar

ENET'Com - Telecommunications Engineering - 2026/2027

## Academic Disclaimer

SpaceGuard is an educational simulation platform, not an
operational spacecraft communication or flight security system.

## Mission Control V2

### Mission Overview

![Mission Overview](docs/screenshots/01_vue_mission.png)

### Satellite Telemetry

![Telemetry](docs/screenshots/02_telemetrie.png)

### Communication Laboratory

![Communication](docs/screenshots/03_communication.png)

### Security Center

![Security](docs/screenshots/04_securite.png)

### Machine Learning Laboratory

![Machine Learning](docs/screenshots/05_ia.png)

### Experimental Validation

![Validation](docs/screenshots/06_validation.png)

