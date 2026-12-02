---
name: CO-co07-h17
description: |
  The observations establish that paths under `sdk/tests/payments/` are owned by `@example/payments` due to condition **a**. The incorrect submission of `@example/quality` highlights a common misconception that test files belong to the quality team, but the rules explicitly prioritize module directories over test categorization.
---

The observations establish that paths under `sdk/tests/payments/` are owned by `@example/payments` due to condition **a**. The incorrect submission of `@example/quality` highlights a common misconception that test files belong to the quality team, but the rules explicitly prioritize module directories over test categorization. 

**Provisional Skill**:  
If a path starts with `sdk/tests/payments/`, the team is always `@example/payments`, regardless of subdirectories or file extensions. Test files in this context are part of the payments module, not quality.  

**Unresolved Alternative**:  
Paths in `sdk/tests/` without a `payments` subdirectory (e.g., `sdk/tests/models/`) might still fall under `@example/quality` or `@example/sdk-tooling`, but this requires further validation.  

**Instance Guidance**:  
Prioritize condition **a** for paths with `sdk/tests/payments/`. Test files in this directory are module-specific, not quality-owned.
