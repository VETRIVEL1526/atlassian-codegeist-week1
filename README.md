# Atlassian Codegeist Week 1

## Exercise and observations

This offline Python exercise uses four fictional issues. Each record holds an ID, a status, days until the due date and an owner. No Atlassian account or API is needed.

The rules assign priority, check allowed status changes, flag overdue and unassigned work and calculate completion. BIT-1 is late. BIT-2 is due today and has no owner. BIT-3 is already done, so it stays off both action lists even though its due date has passed. One of four issues is done (25%).

An empty board returns 0% to avoid division by zero. A blocked issue receives high priority even when its due date is several days away.

## Run on macOS

Open Terminal in this folder. Only Python 3 and its standard library are needed.

```sh
python3 baseline.py --demo
python3 baseline.py
python3 baseline.py --verbose
```

## Baseline results

The run on 28 December 2026 used Python 3.14.3 on macOS. The full inputs, expected values and actual values are in [results.txt](results.txt).

```text
priority               3/3 passed
can_move               3/3 passed
overdue                3/3 passed
unassigned             3/3 passed
completion             3/3 passed
Total                  15/15 passed
```

Each function has three checks. A failed check makes the program exit with a nonzero status.
