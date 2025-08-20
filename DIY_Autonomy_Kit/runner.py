import os, argparse, json, datetime, pathlib, sys, yaml

OUT = pathlib.Path("out")
OUT.mkdir(parents=True, exist_ok=True)

def get_client():
    try:
        from openai import OpenAI
        return OpenAI()  # uses OPENAI_API_KEY env
    except Exception as e:
        print("OpenAI SDK missing or init error:", e, file=sys.stderr)
        raise

def call_model(prompt, model="gpt-4o-mini"):
    client = get_client()
    try:
        # Prefer Responses API
        resp = client.responses.create(model=model, input=prompt)
        text = resp.output_text
        return text
    except Exception as e:
        # Fallback to chat.completions
        try:
            chat = client.chat.completions.create(
                model=model,
                messages=[{"role":"user","content":prompt}]
            )
            return chat.choices[0].message.content
        except Exception as e2:
            raise RuntimeError(f"OpenAI call failed: {e2}") from e2

def daily():
    cfg = yaml.safe_load(open("config.yaml"))
    model = cfg.get("model", "gpt-4o-mini")
    tmpl = pathlib.Path("templates/prompts/money_task.txt").read_text()
    text = call_model(tmpl, model=model)
    # Validate JSON block if present, else wrap as text
    payload = None
    try:
        payload = json.loads(text)
    except Exception:
        payload = {"raw": text}

    stamp = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    (OUT / f"money_task_{stamp}.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("Wrote", f"out/money_task_{stamp}.json")

def weekly():
    cfg = yaml.safe_load(open("config.yaml"))
    model = cfg.get("model", "gpt-4o-mini")
    tmpl = pathlib.Path("templates/prompts/weekly_watchdog.txt").read_text()
    text = call_model(tmpl, model=model)
    stamp = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    (OUT / f"watchdog_{stamp}.md").write_text(text, encoding="utf-8")
    print("Wrote", f"out/watchdog_{stamp}.md")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["daily","weekly"], required=True)
    args = ap.parse_args()
    if args.mode == "daily":
        daily()
    else:
        weekly()
