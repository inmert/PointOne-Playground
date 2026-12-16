# {{title}}

**Question** — What will this experiment measure or build?

**Success criterion** — Define the metric, threshold and minimum sample size before collection.

## Setup

Describe the platform, antenna placement, conditions and required fix quality.
Place raw recordings and detailed notes in `data/{{slug}}/<session>/`.

## Inputs

From the repository root, choose one command:

```sh
python experiments/{{slug}}/main.py --file tests/fixtures/synthetic.nmea
python experiments/{{slug}}/main.py --tcp localhost --seconds 60
```

## Results

No field measurements recorded yet. For each session, note the date, input,
usable sample count, result, limitations and next step. Keep precise locations private.
