# Ethical Load Tester

**An asynchronous HTTP load-testing tool in Python (aiohttp) that sends controlled, rate-limited traffic to a server you own and reports response times as CSV, a log and a graph.**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![asyncio](https://img.shields.io/badge/asyncio-aiohttp-2C5BB4?style=flat-square)
![pandas](https://img.shields.io/badge/pandas-reports-150458?style=flat-square&logo=pandas)

---

## Why "ethical"

Load testing and a denial-of-service attack use the same technique; permission and control are what separate them. This tool is built around control: requests go out in fixed-size batches with a pause between them, the total is capped, and the default target is `localhost`.

## Features

- Concurrent requests with `asyncio` + `aiohttp`, sent in batches of `CONCURRENT_REQUESTS`
- Throttling with `DELAY_BETWEEN_REQUESTS` between batches
- Logs each request's status code and latency to `logs/load_test.log`
- Saves every response time to `reports/load_test_results.csv`
- Plots latency per request to `reports/load_test_graph.png`

## Getting started

```bash
git clone https://github.com/rajul97/ethical-load-tester.git
cd ethical-load-tester
pip install -r requirements.txt
```

Set your target in `src/config.py`:

```python
TARGET_URL = "http://localhost:8000/"   # a server you own or are authorised to test
NUM_REQUESTS = 100
CONCURRENT_REQUESTS = 10
DELAY_BETWEEN_REQUESTS = 0.1            # seconds between batches
```

Run from the repository root:

```bash
python src/load_tester.py
```

Quick local target for a safe first run: `python -m http.server 8000` in another terminal.

## Reading the results

`reports/load_test_results.csv` holds one row per request. Useful numbers to pull out:

```python
import pandas as pd
df = pd.read_csv("reports/load_test_results.csv")
print(df.describe(percentiles=[.5, .95, .99]))
```

The p95 and p99 latencies show how the slowest users experience the site, which averages hide. The CSV committed in this repo is sample output from an earlier 100-request run.

## Project structure

```
ethical-load-tester/
├── src/
│   ├── load_tester.py   async engine + reporting
│   ├── config.py        target and limits
│   ├── logger.py        log setup
│   └── utils.py         creates logs/ and reports/
├── logs/
└── reports/
```

## Roadmap

- [ ] Record status codes and errors in the CSV, not only in the log
- [ ] Ramp-up profiles (step, spike, soak)
- [ ] Command-line flags and a hard safety cap on requests per second

## Legal and ethical use

Only test servers you own or have **written** permission to test. Unauthorised load testing can break the UK Computer Misuse Act 1990 and similar laws elsewhere.

---

**[Rajul Gupta](https://github.com/rajul97)** · MSc Cybersecurity, UWTSD London
