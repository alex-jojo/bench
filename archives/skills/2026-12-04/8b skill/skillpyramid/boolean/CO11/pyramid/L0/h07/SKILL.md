---
name: CO-co11-h07
description: |
  The observation indicates that when the path includes a directory named `models`, the team is `@example/core`. This aligns with the presence of the `models` directory in the path `sdk/tests/payments/v2/custom/models/refund.test.ts`.
---

The observation indicates that when the path includes a directory named `models`, the team is `@example/core`. This aligns with the presence of the `models` directory in the path `sdk/tests/payments/v2/custom/models/refund.test.ts`. 

**Skill**: If the path contains a directory named `models`, the team is `@example/core`. 

**Unresolved Alternative**: The presence of `models` might be part of a broader pattern (e.g., nested directories), but the example confirms that `models` directly maps to `@example/core`. Other conditions (e.g., `payments`, `v2`, or `tests`) do not override this rule in this case. 

**Guidance**: Prioritize checking for `models` directories first, as they directly indicate the `@example/core` team. Further examples would clarify if this pattern holds universally.
