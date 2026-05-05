# Data Contract

No private patient data should be committed to this repository.

## Expected CSV schema

Minimum:

```text
timestamp,axis_v,axis_m,axis_a
```

Optional:

```text
subject_id,session_id,label,source_file
```

If raw accelerometer axes are used:

```text
timestamp,raw_x,raw_y,raw_z
```

then a separate mapping file or README section must state:

```text
raw_x -> axis_?
raw_y -> axis_?
raw_z -> axis_?
```

## Do not include

- names,
- medical record identifiers,
- exact patient identifiers,
- precise home/work GPS traces,
- sensitive clinical notes,
- unlicensed datasets.

## Suggested example

Use small synthetic or public-domain examples only for demonstrating file format.

Validation must be performed on real datasets with appropriate rights and governance.

