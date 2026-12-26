---
name: CO-co04-h19
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/` (i.e., condition **b** is true), the team is **@example/sdk-tooling**. This is confirmed by trajectory **H19**, where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` was correctly labeled as `@example/sdk-tooling`.

**Supporting Evidence:**  
- **Trajectory H19** explicitly links a `sdk/tests/`-prefixed path to `@example/sdk-tooling`.  
- No other conditions (e.g., `a`, `c`, `d`, `e`, `f`) override this mapping in this case, as the path does not contain `payments`, `generated`, `models`, or `v2` directories, and the filename does not uniquely trigger another rule.

**Unresolved Alternatives:**  
- The mapping of `sdk/tests/` to `@example/sdk-tooling` is only confirmed here. Other paths under `sdk/tests/` (e.g., `sdk/tests/payments/...`) might fall under different rules (e.g., condition **a**).  
- The exact logic for other conditions (e.g., how `generated`, `models`, or `v2` directories map to teams) remains unspecified.  

**Guidance for Future Cases:**  
If a path starts with `sdk/tests/` and no deeper directory matches `payments`, `generated`, `models`, or `v2`, assign `@example/sdk-tooling`. Otherwise, evaluate deeper conditions.
