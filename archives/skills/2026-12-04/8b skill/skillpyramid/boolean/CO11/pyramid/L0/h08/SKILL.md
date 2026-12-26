---
name: CO-co11-h08
description: |
  Based on the observation H08, the path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies **condition a** (directory after `sdk/tests/` is `payments`). This directly maps to the `@example/payments` team.
---

Based on the observation H08, the path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies **condition a** (directory after `sdk/tests/` is `payments`). This directly maps to the `@example/payments` team. 

**Skill Induction**:  
Paths under `sdk/tests/payments/` (regardless of subdirectories or filenames) are assigned to `@example/payments` due to **condition a**. While other rules (e.g., `models` directory or `.ts` files) might apply in different contexts, this instance confirms that **condition a takes precedence** when the directory structure matches `sdk/tests/payments/`. 

**Unresolved Alternative**:  
If a path includes both `payments` (via condition a) and `generated` (condition c), the order of evaluation (condition a first) ensures `@example/payments` is still selected. However, this scenario hasn't been tested yet.
