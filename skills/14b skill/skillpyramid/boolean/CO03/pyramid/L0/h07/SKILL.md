---
name: CO-co03-h07
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path includes `v2` or `models` in any directory **and** ends with `.py`, it is assigned to `@example/quality`. This was confirmed by trajectory **H07** (`sdk/src/orders/v2/custom/models/dispatch.py` → `@example/quality`).

**Conditions Tested:**  
- **Condition 1 (a):** The directory immediately after `sdk/src/` is `payments` → **False** (directory is `orders`).  
- **Condition 2 (b):** Path starts with `sdk/tests/` → **False** (starts with `sdk/src/`).  
- **Condition 3:** `(d OR e) AND f` → **True** (`v2` and `models` in path, filename ends with `.py`).  

**Default:**  
If none of the above, assign to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet links `generated` directories or other combinations to specific teams.  
- The role of `@example/sdk-tooling` remains untested in this example.  

**Guidance for Future Cases:**  
1. Check if the path starts with `sdk/tests/` → assign to `@example/sdk-tooling`.  
2. Check if `sdk/src/` is immediately followed by `payments` → assign to `@example/payments`.  
3. If the path contains `v2` or `models` **and** ends with `.py` → assign to `@example/quality`.  
4. Default to `@example/core` otherwise.  

**Caveats:**  
- This rule does not yet account for `generated` directories or files not ending in `.py`.  
- Further feedback is needed to confirm mappings for `@example/sdk-tooling` and `@example/core`.
