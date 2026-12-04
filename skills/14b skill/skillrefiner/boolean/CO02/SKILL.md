---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Evaluate conditions in this strict order:  
1. If path starts with `sdk/tests/` (condition b), label `@example/quality`.  
2. Else, if the path contains `payments` as the immediate directory after `sdk/src/` or `sdk/tests/` (condition a), **then check if any directory component is `generated`/`v2`/`models` (c/d/e)**:  
   - If **any** of c/d/e are present, label `@example/core`.  
   - Else, label `@example/payments`.  
3. Else, if any directory component is `generated`/`v2`/`models` (c/d/e), label `@example/core`.  
4. Else, use default `@example/sdk-tooling`.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

