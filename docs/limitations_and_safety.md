# Limitations and Safety

## Research status

This packet describes a pre-validation research hypothesis.

It is not a medical device, diagnostic system, clinical decision support tool, or patient safety product.

## Prohibited claims

Do not claim:

- "FOG detected"
- "fall detected"
- "patient protected"
- "clinical validation"
- "diagnosis"
- "treatment recommendation"

## Safer wording

Use:

- "lateral instability candidate"
- "FOG-like perturbation candidate"
- "high mediolateral dominance"
- "wearable telemetry signal"
- "early-warning research hypothesis"

## Known risks

The mediolateral component may become large during many non-pathological movements:

- turning,
- sitting,
- lying down,
- phone repositioning,
- watch rotation,
- stair use,
- reaching,
- stepping sideways,
- uneven terrain.

For this reason, a threshold such as `abs(w2) >= 0.8` cannot be interpreted clinically without context.

## Ethical and regulatory caution

Any patient-facing alert system must be validated under appropriate research governance, including:

- ethics review,
- clinical supervision,
- device risk analysis,
- false-positive and false-negative assessment,
- user burden assessment,
- regulatory review where applicable.

## Intended contribution

The contribution is a simple, inspectable feature candidate that may be useful for further research.

Its value depends on external validation.

