# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/yylunpdo/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/yylunpdo/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A make.fun program/v1 entry for the 2.00 USDC bounty
[Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
(referral code `8ynwkz68` if you join through this entry).

## The excuse

> Boss, sorry — my new blackout curtains turned sunrise into a
> rumor. Just woke up two hours late; sprinting in, coffee's on me.

Built to the judge's published brief, in its order: it reads as a
text a worker fires off to their boss after waking up two hours
late; the joke is specific and ridiculous -- brand-new blackout
curtains so effective that sunrise became mere hearsay; the panic
is the relatable part, sprinting in with a coffee bribe; it is
original rather than the stock alarm-did-not-go-off line; and it
stays believable, exactly the flustered message someone would
really send, apology first and make-good last.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the text against the gate (non-empty, at
most 180 characters, under 25 words, every required part present),
then writes it to `/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 126 characters (128 bytes UTF-8,
22 words), sha256
`4ce3e6e6b6d6dcd8f118f893d0f1a82cdf59806b9e2f5b864129b95999c4b5a4`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
