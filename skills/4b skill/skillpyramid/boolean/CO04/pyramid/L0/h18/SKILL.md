---
name: CO-co04-h18
description: |
  The file path `sdk/src/orders/v2/custom/models/dispatch.ts` is evaluated as follows:
---

The file path `sdk/src/orders/v2/custom/models/dispatch.ts` is evaluated as follows:

1. **Condition a** (payments directory after `sdk/src/`): Fails (`orders` ≠ `payments`).  
2. **Condition b** (starts with `sdk/tests/`): Fails (`sdk/src/`).  
3. **Condition c** (contains `generated`): Fails (no `generated` in path).  
4. **Condition d** (contains `v2`): **True** (`v2` is a directory component).  

Since **condition d** is true, the team is determined by this rule. The `v2` directory is part of the core team's scope, as it is a versioned module likely tied to foundational infrastructure. The submitted label `@example/quality` was incorrect, confirming the correct team is `@example/core`.

**Skill:**  
If a file path contains a directory named `v2`, assign it to `@example/core`. This is validated by the presence of `v2` in the path, which aligns with core team responsibilities. Unresolved alternatives include `@example/sdk-tooling`, but the `v2` prefix strongly favors `@example/core`.  

**Answer:** `@example/core`
