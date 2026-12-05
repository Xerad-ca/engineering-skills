---
name: validate-ml-pipeline
description: Validate an ML training or promotion workflow when reproducing an experiment, debugging ordering or stale outputs, or deciding whether a candidate model satisfies an evaluation gate.
---

# Validate ML Pipeline

1. Identify the candidate, agreed baseline, required slices, and metric thresholds. For a first release, use the agreed first-release criteria. Record retrievable code, data and split versions, environment, model configuration, and seed.
2. Trace inputs, dependencies, cache keys, and output versions through the pipeline. Inspect completed task results or run an authorized small-sample smoke test. Check that serving uses the expected labels and preprocessing.
3. Check the split against the deployment task. For time-based backtests, fit each fold using only records and labels available at its simulated training cutoff. Predict using features available at the forecast origin. For generalization to new entities, keep each entity in one split. Fit learned preprocessing on training data only. Tune on validation data. Score the frozen candidate and applicable baseline on the agreed held-out set and slices. Record per-gate values and thresholds. Hold promotion if a gate fails or its evidence is missing or contaminated.
4. For a validation request, return the verdict and evidence. When publication or promotion is in scope, verify the complete version, preprocessing, label mapping, and evaluation metadata before moving any serving pointer. After an authorized rollout, verify the loaded version and a known prediction through the service entry point.

**Example.** Accuracy rises from 91% to 94%, but recall falls to 72% against an 80% floor. Record a failed recall gate and leave the prior version serving even though training succeeded.
