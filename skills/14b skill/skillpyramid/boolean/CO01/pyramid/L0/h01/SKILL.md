---
name: CO-co01-h01
description: |
  Skill:
---

### Skill:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition **a**), the file is owned by **@example/payments**. This overrides other conditions like `generated` (c), `v2` (d), or `.py` (f).  

**Evidence**:  
- In **H01**, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **a** (starts with `sdk/src/payments`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **@example/payments** is the correct team for **a**.  

**Unresolved alternatives**:  
- The presence of `generated` (c) or `v2` (d) might suggest other teams (e.g., tooling or quality), but **a** takes precedence.  
- No evidence yet links `generated`/`v2` to specific teams.  

**Future guidance**: Prioritize **a** (payments directory) over other facts. Use **@example/payments** unless **a** is false.
