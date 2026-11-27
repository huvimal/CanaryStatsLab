# CanaryStatsLab — measured local run

Predeclared sequential-look simulation using conservative Hoeffding bounds for independent bounded trials. No actual rollout, rollback automation or real-service decision guarantee.

## Results

```json
{
  "simulation": [
    {
      "injected_accuracy_gain": 0,
      "uncorrected_alarm_fraction": 0.0,
      "five_look_union_corrected_alarm_fraction": 0.0
    },
    {
      "injected_accuracy_gain": 0.2,
      "uncorrected_alarm_fraction": 0.8575,
      "five_look_union_corrected_alarm_fraction": 0.595
    }
  ],
  "interim_sample_sizes": [
    50,
    100,
    150,
    200,
    250
  ],
  "checks": [
    "Identical systems never trigger positive improvement",
    "Clear bounded improvement triggers"
  ],
  "scope": "Predeclared sequential-look simulation using conservative Hoeffding bounds for independent bounded trials. No actual rollout, rollback automation or real-service decision guarantee."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
