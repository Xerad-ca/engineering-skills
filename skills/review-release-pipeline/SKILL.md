---
name: review-release-pipeline
description: Review CI/CD changes and release readiness when checks can be skipped, an image might be rebuilt after testing, or a cloud rollout needs a promotion or rollback decision.
---

# Review Release Pipeline

1. Identify the candidate commit, target environment, required checks, and last healthy release. Trace the trigger through build, test, publish, and deploy. Verify each mandatory check actually ran and passed for the relevant revision, including a synthetic merge or merge-queue commit when applicable. Inspect skipped jobs and tolerated failures even if the overall status is green.
2. Trace the tested artifact across runners to deployment using an immutable identifier. For a multi-platform image, resolve the index to the manifest for each deployed platform. Compare the manifest used in testing with the one selected in production. State which platforms were exercised and whether tests used a development or production image.
3. For infrastructure changes, confirm the account and stack, review a refreshed preview when drift is suspected, and investigate replacements or deletions. For a rolling update, inspect replacement and readiness behavior. For a canary or blue/green release, trace actual traffic routing. Identify when to halt. Check that the recovery version can safely read and write the current schema before recommending rollback.
4. Give a release verdict grounded in the run, artifact identity, blocking checks, and outstanding evidence. If rollout is authorized, check the running version and a known request through the user-facing route. Keep review-only requests read-only.

**Example.** CI tests the amd64 variant while production runs arm64 from the same index. Report arm64 as untested. Check the arm64 artifact before claiming that the deployed image passed.
