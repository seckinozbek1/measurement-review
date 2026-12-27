# Measurement review

Do two records describe the same mass? One reads **1.25 kg**, the other **1250 g**. Both convert to 1250 grams. A third entry, **1,200 g**, could be read two ways. The script leaves it unresolved and explains why.

This small Python example separates routine conversions from records that need a decision. The output retains the original value, unit and record number so a reviewer can check each decision.

## Try it

With Python 3.10 or later, run these commands from the repository directory. No packages or network access are needed.

    python review.py sample.csv report.csv
    python -m unittest

Use a new output filename each time. The script refuses to overwrite an existing file.

| Input | Grams | Decision |
| --- | ---: | --- |
| 1.25 kg | 1250 | Converted |
| 250 mg | 0.25 | Converted |
| 7 with no unit | | Review the missing unit |
| 4 boxes | | Review the unknown unit |

## Scope

The fixture is entirely synthetic. This is a deterministic CSV example with no training data, performance claims or external services. It accepts non-negative masses in mg, g and kg with a decimal point. It flags comma separators, unrecognised units and values outside the demo limits. It does not infer units or extract data from PDFs. Use trusted CSV inputs only, as the report preserves original text.
