# mini-agent

A coding agent in about 120 lines of plain Python, no framework. It reads a repo, edits code, runs the tests and keeps going until they pass. It comes with guardrails in code and an 8-bug benchmark that scores it.

This is the code from the live workshop **What's Left for Developers When AI Writes the Code** ([shobhanbiswas.com/live](https://shobhanbiswas.com/live/)). In the workshop it shows the agent in 4 parts (the model, the tools, the loop, the context) and how you lock it down and prove it works. You don't need to run anything to follow the session; this repo is here so you can read it, run it and change it afterwards.

Not affiliated with Anthropic. It uses the Anthropic API, so running it costs a little (the full 8-bug benchmark on `claude-haiku-5-5` was under ₹1 in our runs).

## Setup

Needs Python 3.10+ and an Anthropic API key (console.anthropic.com).

```sh
git clone https://github.com/shobhanbiswas11/mini-agent
git clone https://github.com/shobhanbiswas11/bugshop      # the practice repo with planted bugs
cd mini-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
```

## Run it

```sh
python agent.py --repo ../bugshop "What does this repo do?"
python agent.py --repo ../bugshop "pytest is failing. Fix it."
python agent.py --repo /path/to/your/repo "your task"      # try it on your own code
```

`MODEL` picks the model (default `claude-opus-5-5`; `claude-haiku-5-5` is about 40x cheaper). `INR_PER_USD` sets the rate for the ₹ cost line.

## The steps

Each git tag is one stage of the live build. `git checkout step-3` jumps there; `git diff step-2 step-3` shows what it adds.

| Tag | What it adds |
|---|---|
| `step-0` | One call to the model. It can talk, nothing else. |
| `step-1` | The loop and two tools: `list_files`, `read_file`. It explores a repo on its own. |
| `step-2` | Hands: `edit_file`, `run_command`. It fixes a failing test. It will also run a command a README tells it to, or edit a test if someone asks. |
| `step-3` | Guardrails in code (`guardrails.py`): tests are read-only, commands need an allowlist or your yes, no leaving the repo folder. |
| `step-4` | The benchmark (`bench/`): 8 planted bugs, hidden tests, score and ₹ cost per bug. |
| `step-5` | A `search` tool, and the benchmark as a GitHub Action on every pull request. |

## The benchmark

```sh
python bench/run.py               # all 8 bugs in parallel
python bench/run.py --only 03     # one bug
python bench/run.py --cached      # the last saved run
```

Each task copies a clean app (`bench/fixture`), plants one bug (`bench/tasks/*/overlay`), gives the agent only the user's bug report, then puts the original tests back and runs them plus a hidden test the agent never saw. Every run's trace is saved in `bench/results/`.

## What the real tools have that this doesn't

Finding the right code in a 50,000-file repo, context management for long sessions, cost caps, a real sandbox (containers, network rules), observability, and evals on every change. That's the other 95%.
