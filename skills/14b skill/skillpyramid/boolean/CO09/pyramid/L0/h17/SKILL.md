---
name: CO-co09-h17
description: |
  **Skill:**
---

**Skill:**  
If a path starts with `sdk/tests/` (condition b) and contains either `generated` (c) or `v2` (d) at any depth, assign to `@example/sdk-tooling`. This is supported by **trajectory H17**, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` satisfied condition b (starts with `sdk/tests/`) and both c (`generated`) and d (`v2`), leading to the correct label.  

**Unresolved alternatives:**  
- Whether other combinations (e.g., `sdk/src/` with `models` or `payments`) map to different labels remains untested.  
- The role of condition a (`payments` as the immediate directory after `sdk/src/` or `sdk/tests/`) is not confirmed here.  

**Instance-specific guidance:**  
Prioritize condition b (path starts with `sdk/tests/`) and check for presence of `generated` or `v2` directories at any depth. If met, assign to `@example/sdk-tooling`. Otherwise, evaluate remaining conditions.
