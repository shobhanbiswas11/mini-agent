# mini-agent: a coding agent in Python in about 150 lines

**A coding agent is a loop around a model call.** You send the model the task and a list of tools (list files, read a file, edit a file, run a command). When it asks for a tool, your code runs it and sends back the result. When it answers in plain text, it's done. This repo is that loop in plain Python with the Anthropic SDK and no framework: it reads a repo, edits code, runs the tests and keeps going until they pass. It comes with guardrails in code and an 8-bug benchmark that scores it.

The step-by-step write-up, with the code explained and the run results: **[Build a coding agent in Python in 150 lines](https://shobhanbiswas.com/writing/build-a-coding-agent-in-python/)**.

| Part | What it is | Where |
|---|---|---|
| Model | the thing that decides | one `client.messages.create(...)` call in `run_agent()` |
| Tools | plain functions the model can ask you to run | `list_files`, `read_file`, `edit_file`, `run_command`, `search` |
| Loop | call, run the tools, send results back, repeat | `run_agent()`, with a turn limit |
| Context | everything the model knows on this turn | the `messages` list |

On `claude-haiku-5-5` it fixed all 8 benchmark bugs, twice, for ₹0.70 and ₹0.56 in total (runs from 28 Nov 2026).

Not affiliated with Anthropic. It uses the Anthropic API, so running it costs a little.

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

Each git tag is one stage of the build. `git checkout step-3` jumps there; `git diff step-2 step-3` shows what it adds.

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
python bench/run.py --cached      # show the last saved run again
```

Each task copies a clean app (`bench/fixture`), plants one bug (`bench/tasks/*/overlay`), gives the agent only the user's bug report, then puts the original tests back and runs them plus a hidden test the agent never saw. Every run's trace is saved in `bench/results/`.

## What the real tools have that this doesn't

Finding the right code in a 50,000-file repo, context management for long sessions, cost caps, a real sandbox (containers, network rules), observability, and evals on every change. That's the other 95%.

More on what sits around an agent like this: [how Claude Code works under the hood](https://shobhanbiswas.com/writing/claude-code-under-the-hood/) and [harness engineering](https://shobhanbiswas.com/writing/harness-engineering/). Courses: [learnwithshobhan.com](https://learnwithshobhan.com/courses?utm_source=github&utm_medium=readme&utm_campaign=all-access&utm_content=mini-agent).
