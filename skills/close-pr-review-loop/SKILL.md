---
name: close-pr-review-loop
description: Drive a pull request to a clean review when a reviewer has posted findings, fixes have been pushed since the last review, or someone asks to wrap up or merge a PR with open review comments.
---

# Close a PR Review Loop

1. Define done first. A PR is clean only when a review pass on the current head commit reports no Must-fix, Should-fix or Nit, and every Question has an answer. Green CI and a mergeable status prove the tests ran, not that anyone read the latest code. Fix Nits too; leave one open only with a PR reply arguing the change would be wrong. "Minor" or "costs another round" is not an argument.
2. Fix every finding from a pass in one round. Answer each Question in a PR reply, plus a code comment when the answer is non-obvious. Run the touched tests and lint locally, then push once. Each extra push cancels or repeats CI and review runs, and cancelled runs still bill.
3. Confirm a review ran on the new head SHA and posted findings. A run on an older commit has not read the newest work; a run that succeeded without posting reviewed nothing. Before requesting a pass by hand, check the cheap causes: a conflicting branch blocks workflows, and a comment posted while the push-triggered run is queued can cancel it.
4. Repeat until a pass is clean. Report the loop as a table, one row per pass: commit, whether a review ran and posted, counts per severity, and what was done. Write a dash for a pass not yet reported, and 0 only when a reviewer looked. If a third pass still opens blocking findings, stop and escalate. When merging deploys anywhere, the merge stays the user's call.

**Example.** CI is green and the PR reads mergeable, but the only review comment predates a merge conflict that was resolved by hand. The hand-resolved code is unreviewed. Wait for, or request, a pass on the head SHA before calling the PR done.
