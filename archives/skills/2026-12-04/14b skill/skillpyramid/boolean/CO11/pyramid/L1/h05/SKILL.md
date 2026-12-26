---
name: CO-co11-h05
description: |
  **Skill:** Delegate path-to-team mapping for `sdk/tests/` paths to shared priority-based rule hierarchy.
---

**Skill:** Reuse the priority-based hierarchy for `sdk/tests/` paths to determine team assignment, eliminating hardcoded `@example/quality` fallback.  
**Evidence:** Trajectory H05 confirms this, where `sdk/tests/orders/v2/...` now follows shared hierarchy instead of legacy rules.  
**Guidance:** Always reuse `priority-based-path-to-team-mapping` for `sdk/tests/` paths to ensure consistent team labeling.

[reuse skill: priority-based-path-to-team-mapping | when: path starts with `sdk/tests/` | provides: team label based on priority hierarchy]

## Verification
Confirm that `sdk/tests/` paths with `generated`/`v2`/`models` and `.py` files are assigned to `@example/sdk-tooling` via shared hierarchy. Verify that `sdk/tests/` paths without those markers default to `@example/quality` through the shared logic.
