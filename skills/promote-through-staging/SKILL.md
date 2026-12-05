---
name: promote-through-staging
description: Ship a reviewed change when the user says merge, ship it or deploy, when a merge or push might release to production, or when a repo has a staging environment that changes should pass through first.
---

# Promote Through Staging

1. Before acting on "merge", find out what a merge does here. Read the deploy workflows and release docs: which branch deploys where, automatically or by manual trigger. Answer two questions: does merging this PR reach production, and is there a staging environment?
2. Read "merge" and "ship it" as "get it onto staging and verified". If the default branch deploys to staging and production is a separate step, merge. If the default branch deploys to production, ship the change through the repo's staging path and do not merge yet. With no staging, stop with the PR open and say plainly that merging is the production release.
3. Verify on staging. Confirm the running build reports the commit you shipped through a health or version endpoint; a finished deploy job is not proof. Exercise the changed feature itself. Check that staging's scheduled jobs and notifications cannot reach real users. Say what you verified and what you could not reach, such as screens behind a login.
4. Release to production only on a separate, explicit instruction such as "deploy to production" or "go live", given after the staging report. Deploy the exact commit verified on staging. Run read-only smoke checks: the app responds, reports that commit and reaches its database. Never create records or send messages in production to test. Report the live commit and how to roll back.

**Example.** The default branch auto-deploys to a client's production site; staging builds from a separate branch. The user says "merge" on a reviewed invoice-export PR. Ship it to staging, confirm staging's health endpoint shows the PR's commit, run one export there, then report and ask: "Say the word to merge to main, which releases to production."
