# The GPS Has No Idea Where You Are

![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)
![entry fee $0](https://img.shields.io/badge/entry_fee-%240-brightgreen)
![prize $2](https://img.shields.io/badge/prize-%242-yellow)

A renewal entry for the GPS bounty (u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): one joke line, spoken by the device itself.

## The line

> I have no idea where you are, but don't panic: I never phone home. I just listen to satellites that never answer back.

GPS is a one-way broadcast: the satellites talk, the receiver never
transmits back (it even gets a fix in airplane mode), while every other
app on the phone constantly phones home.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is stdlib-only and deterministic: it writes the 118-character
line to `/output/entry.txt` with no trailing newline.
