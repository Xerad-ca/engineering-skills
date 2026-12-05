<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img alt="Xerad Engineering Skills: agent skills for debugging, testing, release review and ML work" src="assets/banner-light.png">
</picture>

[![CI](https://github.com/Xerad-ca/engineering-skills/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/Xerad-ca/engineering-skills/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Agent skills are short checklists that an AI coding agent loads when a task matches. This repo has skills for debugging, testing, release review and ML work. They are written by [Xerad](https://xerad.ca).

## Skills

| Skill | Use it when |
|---|---|
| [close-pr-review-loop](skills/close-pr-review-loop/SKILL.md) | A reviewer posted findings, fixes were pushed since the last review, or someone asks to wrap up a PR with open review comments. |
| [diagnose-container-runtime](skills/diagnose-container-runtime/SKILL.md) | A container fails to pull, start, take traffic, keep files, or reach a dependency. |
| [evaluate-rag](skills/evaluate-rag/SKILL.md) | A RAG answer misses evidence or cites the wrong source, or you are comparing changes to chunking, indexing, reranking or context. |
| [investigate-model-drift](skills/investigate-model-drift/SKILL.md) | A drift alert fires, score distributions shift, or users report worse predictions after a release or a data change. |
| [plan-repo-layout](skills/plan-repo-layout/SKILL.md) | You are adding a service, starting a Python AI project, or moving code across package boundaries. |
| [promote-through-staging](skills/promote-through-staging/SKILL.md) | Someone says merge, ship it or deploy, or a merge or push might release to production or to staging. |
| [review-agent-tools](skills/review-agent-tools/SKILL.md) | An LLM agent's tool gains write access, retries a side effect, or reports it is done. |
| [review-release-pipeline](skills/review-release-pipeline/SKILL.md) | A CI/CD change could skip checks, an image might be rebuilt after testing, or a rollout needs a promote or roll back call. |
| [test-workflow-boundaries](skills/test-workflow-boundaries/SKILL.md) | A change crosses an API, adapter, database, background job or public route, and local tests pass but users still see wrong behavior. |
| [validate-ml-pipeline](skills/validate-ml-pipeline/SKILL.md) | You are reproducing an experiment, chasing stale or misordered outputs, or deciding if a model passes its evaluation gate. |

## Install

Claude Code, for you on every project:

```bash
git clone https://github.com/Xerad-ca/engineering-skills.git
cp -r engineering-skills/skills/* ~/.claude/skills/
```

Claude Code, for one project: copy the skill folders into `<project>/.claude/skills/`.

Other agents that read `.agents/skills/` (for example Codex or OpenCode): copy the skill folders into `<project>/.agents/skills/`.

To use only one skill, copy just its folder, such as `skills/evaluate-rag`.

## Point your agent at them from AGENTS.md or CLAUDE.md

Agents with skill support pick a skill by its description, so they can miss one when the task is worded differently. A few lines in your project's instruction file tell the agent when each skill applies. They also let agents without skill support read the files directly.

Most agents (Codex, OpenCode, Cursor, Gemini CLI and others) read `AGENTS.md`. Add a section like this, and list only the skills you installed:

```markdown
## Skills

Before you start one of these tasks, read the skill file and follow it:

- Fixing review findings or wrapping up a PR: `.agents/skills/close-pr-review-loop/SKILL.md`
- Merging, shipping or deploying: `.agents/skills/promote-through-staging/SKILL.md`
- Adding or changing an agent tool: `.agents/skills/review-agent-tools/SKILL.md`
- Writing tests for a change that crosses an API, database or job: `.agents/skills/test-workflow-boundaries/SKILL.md`
```

Claude Code reads `CLAUDE.md`, not `AGENTS.md`. Use the same list with `.claude/skills/` paths, or name the skill instead of the path, such as "use the `promote-through-staging` skill". If you keep one shared file, add this line to `CLAUDE.md` to import it:

```markdown
@AGENTS.md
```

The paths must match where you copied the skills. For skills installed in `~/.claude/skills/`, use that path.

## Contributing

Pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first, and run `python3 scripts/check_skills.py` before you open one.

To report a security problem, follow [SECURITY.md](SECURITY.md). Please don't open a public issue for it.

## License

MIT. See [LICENSE](LICENSE).
