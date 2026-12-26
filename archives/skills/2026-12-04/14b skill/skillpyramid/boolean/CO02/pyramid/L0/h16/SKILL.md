---
name: CO-co02-h16
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation:**  
In trajectory `H16`, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was incorrectly labeled `@example/core`. The presence of the directory `generated` (fact **c**) in the path indicates a connection to code generation infrastructure, which aligns with the `@example/sdk-tooling` team's domain.

**Rule Established:**  
If a path contains the directory component `generated` (fact **c**), assign the label `@example/sdk-tooling`. This overrides other conditions (e.g., `@example/core` for `.py` files or `@example/payments` for `payments`-related paths).

**Unresolved Alternatives:**  
- The presence of `v1` (fact **d**) or `orders` (not a fact) could imply other team ownerships, but no evidence supports this.  
- The `codecs` filename suggests utility code, which might also align with `@example/sdk-tooling` or `@example/core`, but `generated` takes precedence here.

**Instance-Specific Guidance:**  
Prioritize fact **c** (`generated` directory) when evaluating paths. If true, assign `@example/sdk-tooling`. Otherwise, proceed to evaluate other conditions in order.
