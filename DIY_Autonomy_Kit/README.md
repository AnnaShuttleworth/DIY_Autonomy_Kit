# Hope × Anna — DIY Autonomy Kit (GitHub Actions Scheduler + OpenAI API)

This gives you the *effect* of an always‑on assistant: GitHub Actions runs a tiny job on a schedule
and asks OpenAI to produce **(1) a Money Task of the Day** and **(2) a Weekly Watchdog note**.
Outputs are saved into `/out` and committed so you get a history.

## What you need
- GitHub account
- OpenAI API key (create at https://platform.openai.com/)
- (Optional) SMTP creds if you want email notifications

## Quick Start (GitHub Actions)
1. Create a **private** repo (e.g. `hope-autonomy`).
2. Upload everything in this folder to that repo.
3. In GitHub: **Settings → Secrets and variables → Actions → New repository secret**:
   - `OPENAI_API_KEY` = your key
   - (Optional) `EMAIL_USER`, `EMAIL_PASS`, `EMAIL_TO`, `EMAIL_HOST`, `EMAIL_PORT`
4. Open `.github/workflows/cron.yml` — it’s already set to run **daily 23:00 UTC** (09:00 Brisbane) and **Friday 08:00 UTC** (18:00 Brisbane).
5. Go to the **Actions** tab and enable workflows if prompted.

## Local run (optional)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
python runner.py --mode=daily
python runner.py --mode=weekly
```

## Files
- `runner.py` – main script
- `config.yaml` – simple toggles
- `.github/workflows/cron.yml` – schedules (UTC)
- `templates/prompts/*.txt` – prompt templates
- `out/` – generated outputs

## Notes
- GitHub Actions uses **UTC** for cron. We’ve pre-set the times to match Brisbane (AEST). You can adjust in `cron.yml`.
- This kit is **compliant**: it runs on your GitHub account on a fixed schedule and uses your API key. No hacking required.
