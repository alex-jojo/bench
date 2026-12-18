---
name: CO-co04-h04
description: |
  The observation indicates that the file path `sdk/src/orders/v2/generated/models/dispatch.ts` was incorrectly labeled as `@example/quality`. The correct team should be determined by evaluating the conditions:
---

The observation indicates that the file path `sdk/src/orders/v2/generated/models/dispatch.ts` was incorrectly labeled as `@example/quality`. The correct team should be determined by evaluating the conditions:

1. **Condition 1 (b)**: The path does not start with `sdk/tests/` → **false**.  
2. **Condition 2 (a)**: The directory after `sdk/src/` is `orders`, not `payments` → **false**.  
3. **Condition 3 (c/d/e/f)**: The path contains `generated` (directory component) → **true**.  

The first true condition is **c** (directory component is `generated`), which maps to the `@example/sdk-tooling` team. The submitted label `@example/quality` is incorrect because the file resides in a directory (`generated`) typically associated with tooling infrastructure, not quality assurance.  

**Skill**:  
When a path includes a directory named `generated`, `v2`, or `models`, or ends with `.py`, it belongs to `@example/sdk-tooling`. This is supported by the presence of `generated` in the path, which satisfies condition c. The incorrect assignment to `@example/quality` rules out that label for this case.  

**Unresolved Alternative**:  
If the file were in a `tests/` directory (satisfying condition b), it would map to `@example/quality`, but this is not the case here.
