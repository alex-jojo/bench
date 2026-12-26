---
name: CO-co06-h12
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
In trajectory H12, the file `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` was correctly labeled `@example/payments`. This path satisfies **condition d** (directory component `v2` exists) but **not condition a** (immediate directory after `sdk/src/` is `payments`). The correct label was `@example/payments`, suggesting that **condition d** (presence of `v2`) may map to `@example/payments` in this instance, despite the absence of `payments` as the immediate subdirectory of `sdk/src/`.

**Provisional Skill:**  
> **If a file's path contains the directory component `v2` (condition d), then it is owned by `@example/payments`.**  
>  
> **Note:** This overrides the default behavior implied by condition a (which requires `payments` as the immediate subdirectory of `sdk/src/`). This rule is inferred from the single example provided (H12) and may not generalize to all cases. Alternative explanations (e.g., `v2` being a red herring, or other unobserved conditions) remain unresolved.  

**Unresolved Alternatives:**  
- Could the presence of `v2` in the path be a coincidental correlation with the `@example/payments` label?  
- Might the actual rule involve a combination of `v2` and `sdk/src/` (e.g., `sdk/src/` + `v2` → `@example/payments`)?  
- Are there other unobserved conditions that differentiate this case from others?  

**Instance-Specific Guidance:**  
For future cases, prioritize **condition d** (presence of `v2`) when evaluating labels for paths under `sdk/src/`, unless a stronger rule (e.g., condition a) explicitly applies.
