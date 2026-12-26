---
name: CO-co04-h17
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation from H17**:  
- The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` includes `generated` and `v2` (conditions c and d) and ends with `.py` (condition f).  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Rule Established**:  
If the path does **not** satisfy **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) or **b** (starts with `sdk/tests/`), and **contains** any of:  
- `generated` (c),  
- `v2` (d),  
- `models` (e),  
- or ends with `.py` (f),  
then assign **`@example/sdk-tooling`**.  

**Unresolved Alternatives**:  
- The exact order of evaluation for c, d, e, f (e.g., whether `v2` overrides `generated`) is not tested.  
- No evidence yet links `models` (e) or `.py` (f) alone to `@example/sdk-tooling` without other conditions.  

**Instance-Specific Guidance**:  
- Prioritize checking `a` and `b` first.  
- If false, check for **any** of c, d, e, or f (in any order) to assign `@example/sdk-tooling`.  
- Default to `@example/core` if none apply.  

**Cited Trajectory**: H17.
