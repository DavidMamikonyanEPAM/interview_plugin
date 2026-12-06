# interview plugin

Mock front-end interview for interns, run entirely in the terminal inside Claude Code / CodeMie Claude Code.

The plugin only asks questions and records answers. It doesn't show scores or correct answers. You send the transcript to your mentor, who scores it with the separate mentor plugin (`interview-mentor`, private repo).

## Use

```
/interview            # shows the topic menu
/interview React, CSS # preselect topics
```

Flow: choose topics (and optionally difficulty) → answer the questions one by one → get `interview-transcript-<name>-<date>.md` in the current folder → send that file to your mentor.

## Install (for interns)

Inside Claude Code / CodeMie Claude Code:

```
/plugin marketplace add <repo-url>
/plugin install interview@interview-tools
```

Then run `/interview`. To get new versions later: `/plugin marketplace update interview-tools`.

Requires `python3` (standard library only, no packages to install).

## Install (local test)

```
claude --plugin-dir /path/to/interview_plugin
```

## Updating questions

`data/questions.json` holds questions only, no expected answers. It is generated from the master Excel file in the mentor repo:

```
python3 -I scripts/question_bank.py export-questions --out /path/to/interview_plugin/data/questions.json   # run in the mentor repo
```

Don't edit it by hand. To test with another file: `INTERVIEW_QUESTIONS=/path/questions.json`.

## Scripts

`scripts/question_bank.py` has two commands: `skills` and `questions --skills A,B [--difficulty Basic,Core]`.
