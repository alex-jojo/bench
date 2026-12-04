---
name: CO-co07-h19
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
In trajectory H19, the file path `sdk/src/payments/v1/generated/models/refund.ts` includes:  
- **Fact a** (directory after `sdk/src/` is `payments`) is **true**.  
- **Facts c** (`generated`) and **e** (`models`) are **true**.  
- **Fact f** (filename ends with `.py`) is **false**.  

**Submitted label:** `@example/quality` (incorrect).  

**Inferred conditions:**  
The correct team assignment depends on the **order of conditions**. If **a** (payments module) is evaluated **before** conditions involving `generated` or `models`, then the file belongs to `@example/payments`. However, if `generated`/`models` are prioritized, the label might be `@example/sdk-tooling`.  

**Unresolved ambiguity:**  
The feedback does not confirm whether `@example/payments` or `@example/sdk-tooling` is correct. Both are plausible depending on the condition order.  

---

### Skill for Future Cases  

> **Rule:**  
> If a file path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`.  
> **Otherwise**, if the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`.  
> **Otherwise**, if the path starts with `sdk/tests/`, assign to `@example/quality`.  
> **Default:** `@example/core`.  

**Example application:**  
- `sdk/src/payments/...` → `@example/payments` (even with `generated/models`).  
- `sdk/tests/...` → `@example/quality`.  
- `sdk/src/.../generated/...` → `@example/sdk-tooling`.  

**Unresolved alternative:**  
If `generated`/`models` are considered part of the `payments` module, the label might still be `@example/payments`. This requires explicit condition ordering.  

**Cite:** H19 (incorrect submission of `@example/quality` for a `payments`-module file).
