---
name: CO-co10-h04
description: |
  Skill Induction:
---

The file path `sdk/src/orders/v1/generated/models/dispatch.py` satisfies **condition c** (a directory component is exactly `generated`). According to the evaluation rules, this would map to the team `@example/core`. However, the user submitted `@example/sdk-tooling`, which was incorrect. This implies that **condition c** does not directly map to `@example/sdk-tooling`, and the correct team is instead determined by the default option, which is `@example/core`.

### Skill Induction:
- **Observation**: The path contains `generated` (condition c), but the correct team is not `@example/sdk-tooling`.
- **Conclusion**: The presence of `generated` in the path does not directly determine the team. The default team (`@example/core`) is the correct label when conditions a, b, and c are false.
- **Unresolved Alternative**: The mapping of condition c to a team is unclear, as the user's submission was incorrect. This suggests that the team for condition c may not be `@example/sdk-tooling`, but the evidence does not confirm an alternative.

### Guidance:
- If a file contains `generated` in its path, the team is determined by the default (`@example/core`) unless another condition (a, b, or d/e) is explicitly satisfied.
- Always verify that the conditions are evaluated in order, and the default applies when none of the three conditions are met.
