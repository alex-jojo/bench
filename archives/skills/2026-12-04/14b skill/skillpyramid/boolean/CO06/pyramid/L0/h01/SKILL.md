---
name: CO-co06-h01
description: |
  **Skill:**
---

**Skill:**  
When a file path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is **@example/payments**, regardless of deeper components like `generated`, `v2`, or `.py` files. This overrides other potential conditions (e.g., `generated` or `v2`).  

**Evidence:**  
- Trajectory H01: Path `sdk/src/payments/v2/generated/codecs/refund_codec.py` meets condition **a** (starts with `sdk/src/payments`) and thus maps to **@example/payments**, not **@example/sdk-tooling**.  

**Unresolved Alternatives:**  
- No explicit rule yet links `generated`/`v2` to **@example/sdk-tooling**. Further data may clarify if such paths belong to a different team.  

**Guidance:**  
Prioritize condition **a** (direct `payments` directory under `sdk/src` or `sdk/tests`) first. Only if **a** is false, evaluate other conditions (e.g., `generated`, `v2`, or file extensions).
