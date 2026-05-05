# Hypothesis

## Short version

In wearable accelerometer telemetry, a high transverse or mediolateral component of the gravity-aligned acceleration vector may be a simple deterministic marker of postural instability.

## Engineering formulation

If the acceleration vector is mapped to body-oriented axes:

- vertical axis: `axis_v`
- mediolateral axis: `axis_m`
- anterior-posterior axis: `axis_a`

Then the normalized direction cosine components are:

```text
magnitude = sqrt(axis_v^2 + axis_m^2 + axis_a^2)
w1 = axis_v / magnitude
w2 = axis_m / magnitude
w3 = axis_a / magnitude
```

The candidate risk signal is:

```text
lateral_dominance = abs(w2)
```

The initial candidate threshold is:

```text
lateral_dominance >= 0.8
```

## Interpretation

The hypothesis is not that this threshold proves a fall or Freezing of Gait.

The hypothesis is that this signal may indicate a lateral instability state worth testing as:

- an early-warning feature,
- a low-cost wearable cue trigger,
- a deterministic companion to supervised models,
- or a feature for movement disambiguation.

## Why it may matter

The signal is:

- simple,
- deterministic,
- explainable,
- low-latency,
- suitable for local wearable processing,
- independent of cloud inference.

## What must be tested

- Sensor placement sensitivity.
- Body-axis mapping reliability.
- False positives during turning.
- False positives during sitting, standing, lying down, and postural transitions.
- Subject-to-subject variability.
- Session-to-session variability.
- Comparison against labeled datasets and laboratory ground truth.

