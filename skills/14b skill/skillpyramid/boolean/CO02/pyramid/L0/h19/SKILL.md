---
name: CO-co02-h19
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**  
If a file is in a directory containing `models` **and** has a `.py` extension, assign to `@example/sdk-tooling`. Otherwise:  
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
2. If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. Default to `@example/core`.  

**Observations from H19**:  
- Path: `sdk/src/orders/v1/custom/models/dispatch.ts`  
- Contains `models` (satisfies e) but filename ends in `.ts` (fails f).  
- No `payments` directory (fails a), not in `sdk/tests/` (fails b).  
- Thus, condition 3 (e AND f) is unmet, defaulting to `@example/core`.  
- Submission of `@example/sdk-tooling` was incorrect, confirming that `e` alone is insufficient without `f`.  

**Unresolved Alternatives**:  
- Could `e` (models) alone map to `@example/core`?  
- Is `@example/sdk-tooling` reserved for generated code (c) or API versions (d)?  
- Are there exceptions for non-Python files in `models`?  

**Cite**: H19 invalidates the assumption that `e` alone triggers `@example/sdk-tooling`.
