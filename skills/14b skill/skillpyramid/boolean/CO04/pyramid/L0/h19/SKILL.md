---
name: CO-co04-h19
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation from Trajectory H19**  
- **Path**: `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`  
- **Label**: `@example/sdk-tooling`  
- **Key Facts**:  
  - **b** (path starts with `sdk/tests/`) ✅  
  - **f** (filename ends with `.py`) ✅  
  - **a** (directory after `sdk/tests/` is `payments`) ❌ (it is `orders`)  
  - **c, d, e** (no `generated`, `v2`, or `models` in path) ❌  

**Rule Induction**  
If a file path starts with `sdk/tests/` **and** ends with `.py`, it belongs to `@example/sdk-tooling`. This overrides other conditions like `a` (payments module) or `c/d/e` (generated/v2/models directories).  

**Unresolved Alternatives**  
- What if a file in `sdk/tests/payments/` ends with `.py`? Would it still be `@example/sdk-tooling` or `@example/payments`? (Untested.)  
- How are files in `sdk/src/` with `.py` endings classified? (Unspecified in this trajectory.)  

**Instance-Specific Guidance**  
- Prioritize **b AND f** for `@example/sdk-tooling`.  
- Only apply `@example/payments` if **a** is explicitly true (i.e., path is `sdk/src/payments/...` or `sdk/tests/payments/...`).  
- Use `@example/core` only if **c OR d OR e** is true (e.g., `generated/models/...`).  
- Default to `@example/quality` if none of the above apply.
