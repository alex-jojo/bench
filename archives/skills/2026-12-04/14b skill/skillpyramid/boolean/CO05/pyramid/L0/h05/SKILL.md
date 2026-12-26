---
name: CO-co05-h05
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
If a path contains the directory `generated` or `v2` (conditions **c** or **d**), it is assigned to **@example/sdk-tooling**, even if it also falls under `sdk/tests/payments` (conditions **a** and **b**).  

**Supporting Evidence:**  
- Trajectory **H05** had the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`, which satisfies **b** (starts with `sdk/tests/`), **a** (directory after `sdk/tests/` is `payments`), **c** (`generated`), and **d** (`v2`). Despite meeting **a** and **b**, the correct label was **@example/sdk-tooling**, confirming that **c** or **d** takes precedence.  

**Unresolved Alternatives:**  
- It is unclear whether **a** and **b** alone (without **c** or **d**) would map to **@example/payments** or another team. No historical data confirms this.  
- The role of **e** (`models`) or **f** (`.py` files) remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize **c** or **d** when evaluating paths. If either is present, assign to **@example/sdk-tooling**. Otherwise, proceed to evaluate **a** and **b** for `payments`-related files. Default to other teams if none apply.
