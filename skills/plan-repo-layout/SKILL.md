---
name: plan-repo-layout
description: Choose where a feature, its tests, and runtime assets belong when adding a service, scaffolding a Python AI project, or moving code across package boundaries.
---

# Plan Repo Layout

1. Identify the entry point, who calls it, and which package owns the behavior. In an existing project, read the nearest instructions and build manifest. Trace one comparable feature from its public interface through its implementation and tests. Follow that arrangement unless the requested change exposes a specific problem with it.
2. For a new Python service, start with a package such as `src/predictor/`, `tests/`, a dependency manifest, and the project's lockfile. Put runtime prompts and schemas with their consuming package. Add `evals/` for scored model cases, `notebooks/` for experiments, and `infra/` for deployment definitions when each has real content. Keep large datasets and checkpoints in versioned storage.
3. Give each dependency a clear owner. If training and serving both transform the same feature, have them import one tested implementation. Introduce a shared package when consumers need the same contract. Keep a single-service change local whenever practical.
4. Show only the affected paths and why each belongs there. For an implemented move, check imports, package-data rules, container build paths, and CI filters. Build the artifact, install it in a clean environment, and invoke it from outside the checkout. For a layout proposal, describe that check as pending.

**Example.** After moving a prompt under `src/predictor/prompts/`, load it from the installed wheel in a clean directory. A passing test from the repository root can hide a missing packaged file.
