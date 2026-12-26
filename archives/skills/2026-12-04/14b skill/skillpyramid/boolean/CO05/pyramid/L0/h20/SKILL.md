---
name: CO-co05-h20
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/` and contains no `payments`, `generated`, `v2`, or `models` directories, and the filename ends with `.py`, the team is **@example/core** unless another condition applies. This is supported by trajectory H20, where the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` (no `payments`, `generated`, `v2`, or `models`) was incorrectly labeled as `@example/sdk-tooling`. The correct label here is likely `@example/core` by default, as the path does not meet any other team-specific conditions.  

**Unresolved alternatives:**  
- Could `codecs` imply `@example/sdk-tooling`? Possibly, but the feedback rules this out.  
- Is there a hidden rule for `orders`? Not confirmed by evidence.  

**Guidance:**  
Default to `@example/core` for `sdk/src/` paths lacking `payments`, `generated`, `v2`, or `models`, unless a stricter condition (e.g., `tests/`, `payments/`, or `models/`) explicitly applies.
