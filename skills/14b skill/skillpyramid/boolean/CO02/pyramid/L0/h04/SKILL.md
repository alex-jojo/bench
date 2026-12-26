---
name: CO-co02-h04
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation**:  
When a file path includes any directory component matching `generated`, `v2`, or `models` (conditions c, d, e), it is assigned to `@example/sdk-tooling`. This overrides other potential team assignments (e.g., `@example/payments` or `@example/quality`).  

**Evidence**:  
- **Trajectory H04**: Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` contains `v2` and `generated`, triggering the `@example/sdk-tooling` label. The incorrect submission of `@example/payments` was ruled out by this rule.  

**Unresolved Alternatives**:  
- The exact order of condition evaluation (e.g., whether `generated`/`v2`/`models` takes precedence over `payments`/`tests`) is not explicitly documented but inferred from feedback.  
- No evidence yet confirms whether `models` alone (without `generated` or `v2`) would trigger `@example/sdk-tooling`.  

**Future Guidance**:  
- Prioritize checking for `generated`, `v2`, or `models` in any directory depth first.  
- If none are present, check if the path starts with `sdk/tests/` (assign `@example/quality`) or has `payments` as the immediate child of `sdk/src/` or `sdk/tests/` (assign `@example/payments`).  
- Default to `@example/core` if none apply.  

**Example**:  
A file in `sdk/src/payments/models/file.py` would trigger `@example/sdk-tooling` (due to `models`), not `@example/payments`.
