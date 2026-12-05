# Contributing

Thanks for helping. This repo holds agent skills: short checklists that an AI coding agent loads when a task matches. Each skill is one file, `skills/<name>/SKILL.md`.

By taking part, you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to help

- **Fix a skill.** Found a wrong step, a vague step, or a typo? Open a pull request.
- **Report a problem.** If an agent followed a skill and did the wrong thing, open an issue with the "Skill problem" form. Say which skill, what the agent did, and what it should have done.
- **Propose a skill.** Open an issue with the "New skill" form first. Please do not send a pull request for a new skill until we have talked about it in the issue.
- **Report a security problem.** Do not use a public issue. Follow [SECURITY.md](SECURITY.md).

## The skill format

Every skill lives in `skills/<name>/SKILL.md` and starts with a frontmatter block:

```markdown
---
name: evaluate-rag
description: Evaluate a retrieval-augmented generation system when an answer omits evidence or cites the wrong source.
---
```

The rules:

- **The folder name is the skill name.** The `name` field must match the folder. Use lowercase words joined by hyphens, at most 64 characters.
- **The `description` says when to use the skill.** It is how an agent decides to load it. It is at most 1024 characters.
- **Keep `name` and `description` on one line each.** The check rejects any value that spans more than one line: a `>` or `|` block, or an indented continuation line.
- **The body is short numbered steps.** Four steps is the norm. Each step says what to do and what to look for.
- **The body ends with one concrete example.** Start it with a bold **Example.** and describe one real-looking situation.
- **Write plain and specific.** Name the thing to check. Skip advice that fits any task.
- **Keep secrets and real customer data out.** Use made-up values in examples.
- **One file per skill.** A skill folder holds `SKILL.md` and nothing else.
- **A new skill needs two more edits.** Add a row to the table in `README.md`, and add its name to the dropdown in `.github/ISSUE_TEMPLATE/skill-problem.yml`. The check fails if you miss one.

## Check your change

Run this from the repo root before you open a pull request:

```bash
python3 scripts/check_skills.py
```

It checks the frontmatter, the name, the description length, that the body is not empty, and that the folder holds only `SKILL.md`. It also checks that every skill has a row in the `README.md` table and an option in the issue form dropdown, and that neither lists a skill with no folder or lists one twice. Each README row's link text must match its link. It prints `OK: <n> skills` when all is well. CI runs the same check.

## Open a pull request

1. Fork the repo and make a branch.
2. Change one skill, or make one fix, per pull request.
3. Run `python3 scripts/check_skills.py`.
4. Open the pull request and fill in the template. Say what changed and why.
5. CI must pass before we merge.

The `main` branch is protected. Every change goes through a pull request.

## License

This repo uses the MIT license. By contributing, you agree that your contribution is licensed under it. See [LICENSE](LICENSE).
