---
name: investigate-model-drift
description: Investigate a production drift alert, a change in classification or score distributions, or degraded prediction quality reported by users after a release or upstream data change.
---

# Investigate Model Drift

1. Record the affected workflow, time window, volume, and cohorts. Tie privacy-safe request identifiers to the model version actually served. Choose a comparable healthy baseline and check release timing, seasonality, traffic mix, and label delays.
2. Check error rate, latency, and saturation. Trace source freshness, missing values, schema changes, label mapping, and training-serving preprocessing parity. Replay an affected example when permitted. If ground truth is delayed, label the available measurements as proxies.
3. Measure input and prediction shifts by cohort, recording sample size, effect size, and persistence. Before comparing quality or business outcomes, check which cases received labels and whether that selection changed. Use comparable cohorts and outcome windows. If outcomes are observed only for approved cases, qualify conclusions about all applicants. Investigate whether the relationship between inputs and outcomes has changed. A drift alert by itself does not establish harm.
4. Report impact, evidence, uncertainty, the likely owner, and the next check that would distinguish the remaining explanations. After remediation, verify recovery on the affected cohort and workflow. If sustained degradation meets the retraining policy, evaluate a challenger. Follow the release policy for any containment or rollback.

**Example.** Predicted approvals fall after an encoder update. Replay the same inputs through both encoders and compare transformed values before spending a training run on the symptom.
