#!/usr/bin/env bash
set -euo pipefail

report=static-analysis.md
printf '# Результаты проверок\n\n' > "$report"
printf 'Python %s, %s\n\n' "$(python -c 'import platform; print(platform.python_version())')" "$(uname -s)" >> "$report"

check() {
    local title="$1"
    shift
    local status=0
    printf '## %s\n\n```text\n$ %s\n' "$title" "$*" >> "$report"
    "$@" 2>&1 | tee -a "$report" || status=$?
    printf '\n```\n\nКод возврата: %s\n\n' "$status" >> "$report"
    return "$status"
}

check "1. Black" black --check --diff src tests vulture_whitelist.py
check "2. Flake8" flake8 src --extend-ignore=CCR001
check "3. Когнитивная сложность" flake8 src --select=CCR001 --max-cognitive-complexity=7
check "4. Pyrefly" pyrefly check
check "5.1. Vulture, src" vulture src vulture_whitelist.py
check "5.2. Vulture, tests" vulture tests vulture_whitelist.py
check "6.1. Bandit, src" bandit -r src
check "6.2. Bandit, tests" bandit -r tests -c bandit-tests.yaml
check "7. Pytest" python -m pytest -v
