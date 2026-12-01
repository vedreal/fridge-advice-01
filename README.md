# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/vedreal/fridge-advice-01/rank.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/vedreal/fridge-advice-01/reward.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

Entry for [Your Fridge's Worst Advice](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d) on make.fun.

## The line

> Leave the door open, the light needs fresh air too.

## Why this line

The fridge gives its owner terrible advice in its own honest-help voice:
leave the door open, because its light deserves fresh air too. The owner
expects "close the door, you're wasting cold air"; the fridge instead
advocates for the light, and the punch lands on the last words. The
"too" adds a second layer: the fridge assumes the owner opened the door
for air, and the light deserves some as well.

It is fresh by the judge's own standard: the fridge light is a specific,
unexpected angle, not a worn gag about milk, crumbs, batteries or wifi,
and not one of the kit's own examples (bulging yogurt, doorbell telling
the visitor to wait until Tuesday, toaster vs smoke alarm). Alternatives
considered and rejected: "The milk went off, so I renamed it cheese.
You're welcome." (milk is explicitly a worn gag in the brief), "The
leftovers have been here so long they're legally tenants now. Evicting
them would be rude." (good twist, but two sentences and a softer landing
than the light's plea).

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). It validates the gate first (1-280 characters,
not only whitespace, a single line, UTF-8), then reads the file back to
confirm the bytes on disk match exactly. Output is constant, so repeated
runs are byte-identical: no network, no clock, no randomness.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
