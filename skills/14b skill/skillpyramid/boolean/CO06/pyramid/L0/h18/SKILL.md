---
name: CO-co06-h18
description: |
  **Skill:**
---

**Skill:**  
When a file path includes `generated`, `v2`, or `models` at any depth **and** the filename ends with `.py`, assign `@example/sdk-tooling`. Otherwise, default to `@example/core`.  

**Observations from H18:**  
- Path: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- Contains `generated`, `v2`, and `models` (satisfies c, d, e).  
- Filename ends with `.ts` (not `.py`, so f is false).  
- Condition 3 (`f AND (c OR d OR e)`) is false → default `@example/core` applies.  

**Unresolved Alternatives:**  
- Could `@example/core` also apply to paths with `generated`, `v2`, or `models` regardless of file extension?  
- Is there a scenario where `generated`, `v2`, or `models` alone (without `.py`) triggers a different team?  

**Instance-Specific Guidance:**  
- Confirm that `@example/core` is the fallback for paths with `generated`, `v2`, or `models` **unless** the file is a Python file (`.py`).  
- Ensure `@example/sdk-tooling` is reserved for `.py` files in these directories.
