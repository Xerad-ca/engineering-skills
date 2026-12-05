# Security

## Report a problem privately

Use GitHub's private vulnerability reporting:

https://github.com/Xerad-ca/engineering-skills/security/advisories/new

No GitHub account? Email admin@xerad.ca instead.

Please do not report a security problem in a public issue, a pull request, or a discussion. A public report shows the problem to everyone before it is fixed.

## What counts

This repo holds instructions that an AI agent follows. A skill can be a security problem if it could lead an agent to:

- leak secrets, such as tokens, keys, passwords, or customer data
- run destructive commands, such as deleting data or force-pushing over work
- skip an approval step, such as a review, a sign-off, or a human confirmation
- trust untrusted text, such as a tool result or a retrieved document, as if it were an instruction

A problem in this repo's workflows (the files in `.github/workflows/`) also counts.

A skill that is only vague or wrong is not a security problem. Report that with the "Skill problem" issue form.

## What to include

- The skill or file, such as `skills/review-agent-tools/SKILL.md`.
- What the agent would do if it followed the text.
- How to reproduce it: the task you gave the agent, the agent or tool you used, and what happened.
- Your suggested fix, if you have one.

Do not put real secrets or real customer data in your report.
