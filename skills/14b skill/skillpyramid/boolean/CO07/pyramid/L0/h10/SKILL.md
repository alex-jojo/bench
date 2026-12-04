---
name: CO-co07-h10
description: |
  Skill:
---

### Skill:  
**When a file path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` in its directory structure, it belongs to `@example/sdk-tooling`.**

**Evidence:**  
- Trajectory H10: Path `sdk/tests/payments/v2/generated/models/test_refund.py` includes `sdk/tests/` (condition b) and contains `generated`, `v2`, and `models` (conditions c, d, e). The correct label is **not** `@example/core`, ruling out submissions that prioritize the `.py` extension (condition f) without checking higher-order conditions.  
- The presence of `payments` in the directory structure (condition a) does not override this, as the path is in `sdk/tests/` (not `sdk/src/`), and the `generated`/`v2`/`models` directories indicate tooling infrastructure rather than business logic.  

**Unresolved Alternatives:**  
- Could `@example/quality` apply if the file is strictly a test? No, because the presence of `generated`/`v2`/`models` points to SDK tooling, not quality assurance.  
- Could `@example/payments` apply? No, as the file is in `sdk/tests/`, not `sdk/src/payments/`.  

**Future Guidance:**  
- Always evaluate condition b (path starts with `sdk/tests/`) **before** checking `.py` (condition f).  
- Prioritize directories like `generated`, `v2`, or `models` over filename extensions when determining ownership.
