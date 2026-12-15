# Phase 1 Programming for Security Work

Write small tools that save time and make evidence repeatable. Plan 6 to 8 weeks at 10 hours each week. Work only in labs you own or training platforms that invite testing.

## Topics

1. Python 3 files, requests, JSON, CSV, argparse and error handling in 10 small scripts.
2. Bash pipes, grep, awk, sed and exit codes for log review.
3. HTTP clients, headers, cookies and session handling in your own lab apps.
4. Unit tests for parsers, because broken parsers hide real findings.

## Lab builds

1. Build 1 log parser that counts failed logins by user and hour.
2. Build 1 header checker for sites you own or lab sites only.
3. Build 1 report helper that turns CSV findings into markdown tables.

## Gate

1. Each script has a help flag, tests and a README section.
2. No script sends traffic to a target without an allow list file.
3. You can read unfamiliar Python and explain each function aloud.

## Defender view

Watch web server logs and rate limit logs while your scripts run in the lab. Record request counts so defenders can spot scanning patterns.

## Free resources

[Python documentation](https://www.python.org/doc/) and [picoCTF](https://picoctf.org/) support steady weekly practice.
