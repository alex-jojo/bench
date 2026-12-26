---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Conditions and Labels
1. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), label `@example/payments` (confirmed by CO08/H09, H12, H13, H18, H19, H17, and CO08/H04).
2. Else if the path contains `generated` (c) AND ends with `.py` (f), label `@example/sdk-tooling` (confirmed by CO08/H02, H05, and H06).
3. Else if the path contains `v2` (d), `models` (e), and ends with `.py` (f), label `@example/core` (confirmed by CO08/H07).
4. Else if the path starts with `sdk/tests/` (b), label `@example/quality` (confirmed by CO08/H11, H16, and H10).
5. Default: `@example/payments` (as fallback for all unclassified cases, including CO08/H14 where `models` and `v2` were present but `payments` was the correct label).

## Key Observations
- CO08/H06 shows an exception where `a` and `e` are true, but `@example/quality` was correct. This is unresolved and may require additional conditions.
- CO08/H10 and H12 confirm that `a` overrides `e` and `c` in test paths.
- CO08/H15 and H16 show that `b` alone does not always map to `@example/core` or `@example/quality`.
