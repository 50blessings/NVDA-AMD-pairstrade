# Pairs trading (NVDA/AMD)

Regresses log NVDA on log AMD, trades the spread's 60-day z-score (enter at ±2, exit at 0), and plots the signals.

## Run it

1. Get a free API key at financialmodelingprep.com
2. Set up:

       git clone <this repo> && cd <repo>
       python3 -m venv .venv && source .venv/bin/activate
       pip install -r requirements.txt
       cp .env.example .env     # then paste your key into .env

3. Run:

       python pairs_trading.py

Your `.env` is gitignored and stays on your machine.
