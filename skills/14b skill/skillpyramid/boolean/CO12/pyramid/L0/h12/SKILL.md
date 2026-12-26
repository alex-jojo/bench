---
name: CO-co12-h12
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation**: When a file path starts with `sdk/tests/`, the correct team is **@example/quality**, not **@example/payments**. This is established by the feedback for trajectory H12, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled as `@example/payments`. Since the path satisfies condition **b** (starts with `sdk/tests/`), the team should be **@example/quality**.

**Rule**:  
If a file path **starts with `sdk/tests/`**, assign it to **@example/quality**.  
This overrides other conditions (e.g., presence of `models` or `.py` files) because condition **b** takes precedence in the evaluation order.

**Unresolved Alternatives**:  
- Could there be a scenario where `sdk/tests/` paths belong to **@example/sdk-tooling** or **@example/core**?  
  - Unlikely, as tests are typically managed by the **quality** team.  
- What if a path has both `sdk/tests/` and `payments/`?  
  - Condition **a** would take precedence, but this case does not apply here.  

**Supported by**: Trajectory H12.
