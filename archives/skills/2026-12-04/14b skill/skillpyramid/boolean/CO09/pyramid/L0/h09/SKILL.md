---
name: CO-co09-h09
description: |
  Skill: Default Label for Non-Matching Paths
---

### Skill: Default Label for Non-Matching Paths

**Observation:**  
When the path does not meet condition **a** (directory after `sdk/src/` is `payments`), does not start with `sdk/tests/` (condition **b**), and lacks any directory component of `generated`, `v2`, or `models` (conditions **c**, **d**, **e**) **and** the filename ends with `.py` (condition **f**), the **default label** `@example/core` is used.

**Evidence from Trajectory H09:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- **a** is false (directory is `orders`, not `payments`).  
- **b** is false (starts with `sdk/src/`, not `sdk/tests/`).  
- **c**, **d**, **e** are false (no `generated`, `v2`, or `models` in the path).  
- **f** is true (filename ends with `.py`).  
- Since **a**, **b**, and **(c OR d OR e) AND f** are all false, the **default** `@example/core` applies.  

**Unresolved Alternative:**  
If a path includes `generated`, `v2`, or `models` **and** ends with `.py`, it would trigger `@example/sdk-tooling`. However, this case does not meet that criteria.  

**Future Guidance:**  
For files in `sdk/src/` or `sdk/tests/` that do not match **a** or **b**, and lack `generated`, `v2`, or `models` in their directory structure, use the **default** `@example/core`.
