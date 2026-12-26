---
name: CO-co04-h08
description: |
  Provisional Skill for Future Cases
---

### Provisional Skill for Future Cases

**Observation:**  
If a file path starts with `sdk/tests/` (condition **b**), the correct label is **`@example/quality`**, not `@example/sdk-tooling`. This is inferred from the historical submission **H08**, where the path `sdk/tests/orders/v1/generated/models/test_dispatch.py` (which satisfies **b**, **c**, **e**, and **f**) was incorrectly labeled `@example/sdk-tooling`. The feedback confirms that the correct label must be a different team.

**Guidance:**  
- **Rule:** When the path starts with `sdk/tests/` (condition **b**), assign **`@example/quality`**.  
- **Unresolved Alternatives:** Other conditions (e.g., **a**, **c**, **d**, **e**, **f**) may override this if they apply, but **b** takes precedence in this case.  
- **Caveat:** This inference is based on a single observation. Further examples are needed to confirm this rule definitively.  

**Supporting Trajectory ID:** H08.
