---
name: CO-co11-h09
description: |
  The observations establish that paths starting with `sdk/tests/` (condition b) are consistently assigned to `@example/sdk-tooling`. This is confirmed by the example where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies condition b, leading to the correct label.
---

The observations establish that paths starting with `sdk/tests/` (condition b) are consistently assigned to `@example/sdk-tooling`. This is confirmed by the example where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies condition b, leading to the correct label. 

**Skill:**  
Paths beginning with `sdk/tests/` are owned by `@example/sdk-tooling`. This rule is validated by the example, where the presence of `sdk/tests/` in the path directly maps to the team. Other conditions (e.g., `generated`, `v2`, or `models` directories) do not override this assignment due to the ordered evaluation of conditions. 

**Unresolved Alternative:**  
A path could theoretically satisfy both `sdk/tests/` and a `generated` directory, but the ordered evaluation ensures condition b takes precedence. No evidence contradicts this prioritization.
