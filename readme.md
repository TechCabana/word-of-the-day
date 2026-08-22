<div align="center">

# Word of the Day SMS

**A personal script that texts you a new word every day**

[![License](https://img.shields.io/github/license/TechCabana/word-of-the-day?style=flat&color=blue)](LICENSE)
[![Language](https://img.shields.io/github/languages/top/TechCabana/word-of-the-day?style=flat)](https://github.com/TechCabana/word-of-the-day)
[![Status](https://img.shields.io/badge/status-maintenance-D29922?style=flat)](#)
[![Last commit](https://img.shields.io/github/last-commit/TechCabana/word-of-the-day?style=flat)](https://github.com/TechCabana/word-of-the-day/commits/main)

[Overview](#overview) ·
[Installation](#installation) ·
[Architecture](#architecture) ·
[Testing](#testing) ·
[Contributing & Licence](#contributing--licence)

</div>

---

> **TL;DR** Word of the Day SMS pulls a word from the Wordnik API and texts it to one phone via Twilio, run by hand or on a daily Windows Task Scheduler trigger.

## Overview

| | |
| --- | --- |
| **Status** | Maintenance: finished, fixes only |
| **Stack** | Python, Wordnik API, Twilio API |
| **Hosting** | None. Runs locally, scheduled by Windows Task Scheduler |
| **License** | MIT |

### Goal

Get the daily "word of the day" onto a phone as a text message without opening an app for it. The script fetches the word, its definition, and an example sentence from Wordnik, formats them into one SMS, and sends it through Twilio. "Finished" means it runs unattended, once a day, on a single Windows machine.

### Scope

| In scope | Not in scope |
| --- | --- |
| Fetching the word of the day from Wordnik | A UI or web dashboard |
| Formatting and sending one SMS via Twilio | Multiple recipients or a subscriber list |
| Logging each run to a local file | Cross-platform scheduling (cron, launchd) |
| Manual runs and Windows Task Scheduler automation | Retry/backoff beyond the single Twilio attempt |

---

## Installation

Written for a fresh clone on Windows, since that is the only platform this has been set up on.

### Prerequisites

| Requirement | Version | Notes |
| --- | --- | --- |
| Windows | any recent version | Task Scheduler automation assumes Windows |
| Python | 3.6+ | [python.org](https://www.python.org/downloads/), check "Add Python to PATH" during install |
| Wordnik account | free tier | For the word-of-the-day API key |
| Twilio account | free trial or paid | Free trial covers this use case; a paid number removes the trial's send limits |

### 1. Clone

```bash
git clone https://github.com/TechCabana/word-of-the-day.git
cd word-of-the-day
```

### 2. Install

```cmd
pip install requests twilio
```

There is no `requirements.txt` in the repo; these are the only two third-party packages the script imports.

### 3. Run

```cmd
python WordOfTheDay.py
```

### 4. Verify

There is no automated test suite (see [Testing](#testing)). Verification means running the script once and confirming two things: an SMS arrives on the configured phone within a few seconds, and `word_of_day.log` gets a new line ending in `Message sent successfully! SID: ...`. To check the fetch and formatting without spending a Twilio send, comment out the `send_sms(final_message)` call and add a `print(final_message)` in its place.

### 5. Configure

The script reads its credentials with `os.getenv(...)`, each with an obviously fake fallback value. There is no `.env` file support: no `python-dotenv` import exists in `WordOfTheDay.py`, so a value only reaches the script if it is set as a real OS environment variable, or the fallback constant at the top of the file is edited directly. Editing the file is what the script's own defaults are written for, but it means the credential ends up in a file that `git` can see, so keep this repo private if you go that route.

| Variable | Required | Where to get it | Purpose |
| --- | --- | --- | --- |
| `WORDNIK_API_KEY` | yes | Wordnik account, API section, Request API Key | Authenticates the word-of-the-day lookup |
| `TWILIO_ACCOUNT_SID` | yes | Twilio Console (starts with `AC`) | Identifies the Twilio account |
| `TWILIO_AUTH_TOKEN` | yes | Twilio Console (click the eye icon to reveal) | Authenticates Twilio API calls |
| `TWILIO_PHONE_NUMBER` | yes | Twilio Console, Phone Numbers, Manage, Buy a number | The number Twilio sends from |
| `MY_PHONE_NUMBER` | yes | Your own mobile number, with country code (e.g. `+1...`) | The number that receives the text |

`WordOfTheDay.py` refuses to run against the placeholder values: `main()` checks the API key and Account SID against their defaults and exits with an error message instead of sending a broken request.

### Everyday use

| Task | Command |
| --- | --- |
| Send today's word right now | `python WordOfTheDay.py` |
| Check whether the last scheduled run worked | Open `word_of_day.log`, or check Task Scheduler's "Last Run Result" (`0x0` is success) |
| Change the daily send time | Task Scheduler, find the task, Properties, Triggers, edit the time |
| Re-run a missed day by hand | Task Scheduler, right-click the task, Run |

### Automating with Windows Task Scheduler

For daily delivery without opening VS Code:

1. Open Task Scheduler (`Win + R`, type `taskschd.msc`).
2. **Create Basic Task**, name it (e.g. `Daily Word SMS`), then **Next**.
3. Trigger: **Daily**, choose a time, then **Next**.
4. Action: **Start a program**. Program/script: `python`. Arguments: `WordOfTheDay.py`. Start in: the full path to this repo's folder. Then **Next**, **Finish**.

### If it does not work

| Symptom | Cause | Fix |
| --- | --- | --- |
| Script prints "Please configure your Wordnik API key" | `WORDNIK_API_KEY` unset or still the placeholder | Set the environment variable or edit the constant, then re-run |
| Script prints "Please configure your Twilio credentials" | `TWILIO_ACCOUNT_SID` unset or still the placeholder | Same as above, for the Twilio values |
| No SMS, no obvious error | Wordnik or Twilio request failed | Check `word_of_day.log`. Both API calls log their own errors with a timestamp |
| Task Scheduler task shows a non-zero "Last Run Result" | Wrong working directory, or `python` not on the system PATH used by Task Scheduler | Confirm "Start in" points at the repo folder, and that `python --version` works from a fresh Command Prompt |

---

## Architecture

### Tools and technologies

![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?style=flat&logo=python&logoColor=white)

| Layer | Choice | Why this one |
| --- | --- | --- |
| Language | Python | Small script, no build step, easy to schedule on Windows |
| Data source | [Wordnik API](https://www.wordnik.com/) | Free tier, has a dedicated word-of-the-day endpoint |
| Delivery | [Twilio](https://www.twilio.com/) | Established SMS API with a free trial tier |
| Scheduling | Windows Task Scheduler | Native to the only OS this has been run on; no extra dependency |
| Logging | Python's `logging` module, to `word_of_day.log` | Stdlib, no setup, enough for a single daily job |

### How the pieces fit

```mermaid
flowchart LR
    T[Task Scheduler] -->|daily trigger| S[WordOfTheDay.py]
    S -->|GET word of the day| W[Wordnik API]
    W -->|"word, definition, example"| S
    S -->|send SMS| X[Twilio API]
    X -->|deliver| P[Phone]
    S -->|write| L[word_of_day.log]
```

<!-- ASCII fallback:
```
Task Scheduler ──> WordOfTheDay.py ──> Wordnik API (word/definition/example)
                         │
                         ├──> Twilio API ──> Phone (SMS)
                         `──> word_of_day.log
```
-->

### End to end walk-through

1. Windows Task Scheduler starts `python WordOfTheDay.py` at the configured daily time (or a person runs it by hand).
2. `get_word_of_the_day()` calls the Wordnik `wordOfTheDay` endpoint and pulls out the word, the first definition, and the first example sentence (falling back to the API's `note` field if no example is present).
3. `main()` strips stray `<i>`/`<b>` HTML tags from the definition and example, builds the SMS text, and truncates the example if the full message would exceed 1500 characters.
4. `send_sms()` hands the message to the Twilio client, which delivers it to `MY_PHONE_NUMBER`.
5. Every step logs a timestamped line to `word_of_day.log`, including a failure at either API, so a missed day is diagnosable without re-running anything.

<details>
<summary><b>Why this approach, and what was rejected</b></summary>

| Decision | Alternative considered | Why the choice was made |
| --- | --- | --- |
| Windows Task Scheduler for scheduling | `cron` / a hosted scheduler | The only machine this runs on is Windows; Task Scheduler needs no extra install or hosting cost |
| Wordnik for the word source | A hand-maintained word list | Wordnik already curates a daily word with a definition and example, which is the whole point of the script |
| Twilio for delivery | Email, a push notification | SMS reaches a phone with no app to check; Twilio's free trial was enough to prove the idea out |
| Env vars with hardcoded placeholder fallbacks, no config file | A `.env` file with `python-dotenv`, or a YAML/JSON config | Keeps the dependency list at two packages; the placeholder fallbacks double as a built-in "did you forget to configure this" check |

</details>

<details>
<summary><b>Data model</b></summary>

The script doesn't persist anything. It consumes one Wordnik API response per run and discards it after building the SMS. The fields it actually reads:

```json
{
  "word": "serendipity",
  "definitions": [{ "text": "The occurrence of events by chance in a happy way." }],
  "examples": [{ "text": "The serendipity of meeting her old friend at the airport made her day brighter." }],
  "note": null
}
```

| Field | Type | Notes |
| --- | --- | --- |
| `word` | string | Used as-is, uppercased for the SMS |
| `definitions[0].text` | string | Only the first definition is used |
| `examples[0].text` | string | Falls back to `note` if `examples` is empty; falls back to a fixed string if both are empty |

</details>

<details>
<summary><b>Project structure</b></summary>

```
word-of-the-day/
├── WordOfTheDay.py      the entire application: fetch, format, send, log
├── LICENSE              MIT license text
└── README.md            this file
```

`word_of_day.log` is created by the script on first run and is not committed.

</details>

---

## Testing

There is no automated test suite: nothing under a `tests/` directory, no `pytest`/`unittest` invocation, and no CI workflow to run one.

**TODO(owner):** if test coverage is wanted here, the natural seam is `get_word_of_the_day()`'s parsing logic (definition/example extraction, HTML-tag stripping, the 1500-character truncation), which can be tested with a mocked Wordnik response without touching the real API or sending a real text.

The manual check that exists today is covered in [Verify](#4-verify) above: run the script once and confirm the SMS and the log line both appear.

---

## Contributing & Licence

### Contributing

Issues and pull requests are welcome. Open an issue before starting anything
large, so the approach can be agreed first. Commits follow
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), and work
lands on `main` through a pull request.

### Licence

Released under the MIT licence. The full text is in [LICENSE](LICENSE),
and it covers the code in this repository only.

### Credits and third-party terms

- Word data comes from the [Wordnik API](https://www.wordnik.com/). A free-tier account and API key are required, and use is subject to Wordnik's own terms.
- SMS delivery uses the [Twilio API](https://www.twilio.com/). A Twilio account and phone number are required, and use is subject to Twilio's own terms and pricing.

---

<div align="center">

<sub>Built and maintained by <a href="https://github.com/TechCabana">TechCabana</a></sub>

</div>
