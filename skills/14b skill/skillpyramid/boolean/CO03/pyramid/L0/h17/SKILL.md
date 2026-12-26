---
name: CO-co03-h17
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observations from Trajectory H17:**
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` contains the directory component `models` (fact **e** is true).
- The path starts with `sdk/tests/` (fact **b** is true).
- The filename ends with `.py` (fact **f** is true).

**Condition Evaluation Order:**
1. **Condition 1:** If a directory component is `models` (**e**), assign `@example/core`.
2. **Condition 2:** If the path starts with `sdk/tests/` (**b**), assign `@example/quality`.
3. **Condition 3:** If the filename ends with `.py` (**f**), assign `@example/sdk-tooling`.

**Conclusion:**
- Fact **e** (models in the path) is true and evaluated first, overriding **b** (sdk/tests/). Thus, the correct label is **`@example/core`**, not `@example/quality`.

**Unresolved Alternatives:**
- The condition order could vary (e.g., **b** might be first in other instances). This example confirms that **e** takes precedence here but does not rule out other possibilities for different paths.

**Instance-Specific Guidance:**
- Prioritize directory components like `models` (fact **e**) over `sdk/tests/` (fact **b**) when determining ownership.
