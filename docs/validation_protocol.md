# Suggested Validation Protocol

This document proposes a conservative validation path for the lateral dominance hypothesis.

## Stage 1: Dataset binding

Use real datasets with accelerometer telemetry and labels when available.

Required checks:

- exact column names,
- sampling rate,
- device placement,
- axis orientation,
- subject identifier,
- session identifier,
- label definitions,
- missing data,
- duplicate samples,
- timestamp consistency.

## Stage 2: Axis mapping

Before any metric is interpreted, define:

```text
raw_x/raw_y/raw_z -> axis_v/axis_m/axis_a
```

If mapping is unknown, mark the result as:

```text
mapping_status = UNCERTAIN
```

Do not claim instability from uncertain axis mapping.

## Stage 3: Movement disambiguation

Evaluate separately:

- straight walking,
- turning,
- start hesitation,
- sitting,
- standing,
- lying down,
- sit-to-stand,
- stand-to-sit,
- freezing-like events if labels exist.

The main risk is confusing intentional movement transitions with instability.

## Stage 4: Event-centered analysis

For labeled events, test whether alerts occur:

- before event,
- at event,
- after event.

Suggested lag windows:

```text
[-50, 0]
[-25, 0]
[-10, 0]
[0, +10]
[-10, +10]
[-25, +25]
[-50, +50]
```

## Stage 5: Metrics

Point-level metrics:

- TP,
- FP,
- TN,
- FN,
- precision,
- recall,
- specificity,
- F1.

Event-level metrics:

- total events,
- matched events,
- unmatched events,
- event recall,
- median lag to first alert,
- min lag,
- max lag.

Operational metrics:

- alert density,
- false alerts per minute,
- mean alert duration,
- battery cost estimate,
- latency.

## Stage 6: Decision criteria

The hypothesis becomes interesting only if it shows:

- reproducibility across sessions,
- acceptable false-positive rate,
- useful early-warning lag,
- robustness to sensor placement,
- ability to separate turning/postural transitions from instability.

The hypothesis should be rejected or revised if the signal is mostly explained by:

- phone/watch placement,
- intentional turns,
- sit/stand transitions,
- lying down,
- sensor saturation,
- timestamp artifacts,
- subject-specific posture differences.

