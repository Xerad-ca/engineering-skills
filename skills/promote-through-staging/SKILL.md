---
name: promote-through-staging
description: Ship a reviewed change when the user says merge, ship it or deploy, or when a merge or push might release to production or to a staging environment.
---

# Promote Through Staging

1. Before acting on "merge", read the deploy workflows and release docs. Learn which branch deploys where and how, whether merging this PR reaches production, and whether staging exists. Only a PR whose review loop is clean is ready to ship; if it is not, run close-pr-review-loop first.
2. If merging deploys nothing, merge as asked and say so. Otherwise, read "merge" and "ship it" as "get it onto staging and verified". First check that staging's jobs and notifications cannot reach real users; if they can, stop and say so. If the default branch deploys to staging, merge. If it deploys to production, get the change onto staging the way the repo documents, such as a PR or fast-forward into the staging branch, and do not merge yet; if no path is documented, stop and ask. Never force-push a shared staging branch, and check recent staging deploys, or ask, to see whether someone is verifying there. With no staging, stop with the PR open and say plainly that merging is the production release.
3. Verify on staging. Confirm the running build reports the commit you shipped, through a health or version endpoint or the deploy record; a finished deploy job is not proof. Exercise the changed feature itself. Say what you verified and what you could not reach, such as screens behind a login.
4. Release to production only on an explicit instruction such as "deploy to production" or "go live". If staging exists and is not yet verified, say what is unverified and ask whether to skip it. Release the code verified on staging; if the release makes a new commit, such as a squash merge, check its tree matches the commit verified on staging; if the default branch moved since, update the branch, verify on staging again, then release. Run read-only smoke checks: the app responds, reports the released commit and reaches its database or other key dependency. Never create records or send messages in production to test. Report the live commit and how to roll back.

**Example.** The repo has no staging, and merging to the default branch deploys to production. The user says "merge" on a reviewed PR. Leave it open and reply: "Merging releases this straight to production. Say 'merge to production' and I will."
