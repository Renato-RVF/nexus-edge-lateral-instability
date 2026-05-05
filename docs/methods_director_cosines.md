# Methods: Direction Cosines From Wearable Telemetry

## Inputs

Minimum required columns:

```text
timestamp
axis_v
axis_m
axis_a
```

Alternative raw columns may be used if a deterministic mapping is documented:

```text
raw_x -> axis_?
raw_y -> axis_?
raw_z -> axis_?
```

No inference should be performed unless the mapping from raw device axes to body axes is explicit.

## Vector magnitude

```text
magnitude = sqrt(axis_v^2 + axis_m^2 + axis_a^2)
```

If magnitude is zero, directional components are undefined and should be recorded as null or zero with a warning flag.

## Direction cosine components

```text
w1 = axis_v / magnitude
w2 = axis_m / magnitude
w3 = axis_a / magnitude
```

Suggested semantic mapping:

```text
w1 = vertical dominance
w2 = mediolateral/transverse dominance
w3 = anterior-posterior/propulsion dominance
```

## Candidate lateral instability score

```text
lateral_dominance = abs(w2)
```

Candidate classification:

```text
NORMAL: lateral_dominance < 0.5
WARNING: 0.5 <= lateral_dominance < 0.8
CRITICAL_CANDIDATE: lateral_dominance >= 0.8
UNKNOWN: missing or unmapped axes
```

These thresholds are not validated. They are provided only as a starting point for falsification and calibration.

## Optional smoothing

For wearable use, raw sample-level classification may be too noisy. A validation study should compare:

- sample-level classification,
- rolling median,
- rolling mean,
- hysteresis,
- subject-specific baseline,
- session-specific calibration.

## Required audit fields

Every processed row should preserve:

- source file,
- subject/session if available,
- timestamp or sample index,
- raw axes,
- mapped canonical axes,
- computed magnitude,
- w1/w2/w3,
- classification,
- mapping status,
- threshold version.

