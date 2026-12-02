---
name: CO-co11-h15
description: |
  The observations establish that when a file path contains directories like `generated`, `v2`, or `models` (facts c, d, e), it maps to `@example/sdk-tooling`. However, in the example, the correct label is `@example/core`, suggesting that none of the conditions were met. This contradicts the presence of fact a (directory after `sdk/src` is `payments`). The evidence rules out the possibility that condition a directly maps to `@example/payments` in this case. The unresolved alternative is that the conditions may prioritize other facts (e.g., f) or the default applies despite a being true.
---

The observations establish that when a file path contains directories like `generated`, `v2`, or `models` (facts c, d, e), it maps to `@example/sdk-tooling`. However, in the example, the correct label is `@example/core`, suggesting that none of the conditions were met. This contradicts the presence of fact a (directory after `sdk/src` is `payments`). The evidence rules out the possibility that condition a directly maps to `@example/payments` in this case. The unresolved alternative is that the conditions may prioritize other facts (e.g., f) or the default applies despite a being true. 

**Skill:**  
If a file path includes `generated`, `v2`, or `models` (facts c, d, e), it is assigned to `@example/sdk-tooling`. However, if none of the conditions (a, b, c, d, e) are met, the default `@example/core` is used. The example shows that even with fact a true, the default may override, indicating potential ambiguity in condition prioritization.
