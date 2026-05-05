# Nexus Edge Research Packet

Deterministic wearable telemetry hypothesis for lateral instability screening.

This repository is a small research packet, not a medical product.

## Purpose

This project documents a simple engineering hypothesis:

> The transverse or mediolateral dominance of the gravity-aligned acceleration vector, expressed through direction cosines or equivalent normalized components, may act as a simple deterministic proxy for postural instability in wearable telemetry.

The intended use is open technical review. The goal is to let qualified researchers test, criticize, refute, or improve the idea using real motion datasets and controlled experiments.

## What this is

- A research hypothesis.
- A minimal deterministic signal-processing approach.
- A wearable-oriented edge/offline concept.
- A reproducible starting point for validation.

## What this is not

- It is not a clinically validated fall detector.
- It is not a Freezing of Gait diagnostic system.
- It is not a medical device.
- It should not be used for patient care without formal validation, ethics review, and regulatory evaluation.

## Core idea

Given accelerometer telemetry aligned or mapped to patient/body axes:

- `axis_v`: vertical component
- `axis_m`: mediolateral or transverse component
- `axis_a`: anterior-posterior component

Compute normalized directional components:

```text
magnitude = sqrt(axis_v^2 + axis_m^2 + axis_a^2)
w1 = axis_v / magnitude
w2 = axis_m / magnitude
w3 = axis_a / magnitude
```

The working hypothesis is that high absolute mediolateral dominance:

```text
abs(w2) >= 0.8
```

may indicate a critical lateral instability pattern in some body/sensor configurations.

This threshold is not validated. It is only a candidate value for testing.

## Suggested repository contents

- `docs/hypothesis.md` - concise statement of the idea.
- `docs/methods_director_cosines.md` - deterministic math.
- `docs/validation_protocol.md` - how researchers could test it.
- `docs/limitations_and_safety.md` - what must not be claimed.
- `docs/contact_template.md` - humble outreach message.
- `data/README.md` - expected CSV schema.
- `src/director_cosines.py` - minimal reference implementation.

## Minimal command

```bash
python src/director_cosines.py --input data/example.csv --output outputs/features.csv
```

## Minimal test

```bash
python -m unittest discover tests
```

## Research questions

1. Does high mediolateral dominance precede or coincide with externally labeled instability, turning, start hesitation, or fall-risk events?
2. Does the signal generalize across sensor position, subject, session, gait speed, and device?
3. Can it distinguish lateral instability from intentional turning or postural transitions?
4. Is a fixed threshold useful, or is subject/session calibration required?
5. Can a low-latency wearable cue be triggered with an acceptable false-positive rate?

## Preferred wording

Use:

- "lateral instability proxy"
- "FOG-like perturbation candidate"
- "early-warning hypothesis"
- "wearable telemetry research prototype"

Avoid:

- "FOG detected"
- "fall detected"
- "clinical diagnosis"
- "validated medical alert"

## Status

Pre-validation research artifact.

## Author

Renato Valente Ferreira  
Civil Engineer | Occupational Safety Engineer | Currently pursuing an MBA in Artificial Intelligence

## License

Code is released under the MIT License.

Documentation is released under the Creative Commons Attribution 4.0 International License.

No clinical use is authorized.
