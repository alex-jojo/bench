---
name: state-prediction-q02-h19
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K1 (inspects B):**  
  - When **BOTH_LEFT** (both blue cards in positions 1–3), **swap positions 2 and 5**.  
  - *Evidence:* Step 3 of H19: Before `[R21, B47, B93, G74, R28, G31]` → After `[R21, R28, B93, G74, B47, G31]`.

- **K2 (inspects G):**  
  - When **SPLIT** (one green in 1–3, one in 4–6), **swap positions 3 and 6**.  
  - *Evidence:* Step 2 of H19: Before `[R21, B47, G31, G74, R28, B93]` → After `[R21, B47, B93, G74, R28, G31]`.

- **K3 (inspects R):**  
  - When **BOTH_RIGHT** (both red cards in 4–6), **swap positions 1 and 4**.  
    - *Evidence:* Step 1 of H19: Before `[G74, B47, G31, R21, R28, B93]` → After `[R21, B47, G31, G74, R28, B93]`.  
  - When **BOTH_LEFT** (both red cards in 1–3), **rotate first three positions left** (1→2, 2→3, 3→1).  
    - *Evidence:* Step 4 of H19: Before `[R21, R28, B93, G74, B47, G31]` → After `[B93, R21, R28, G74, B47, G31]`.

**Applicability:**  
- These rules apply to the observed branch cases in H19.  
- Unresolved cases: No evidence for other branches (e.g., K1/BOTH_RIGHT, K2/BOTH_LEFT, K3/SPLIT) in this trajectory.  

**Untested Possibilities:**  
- Rules for other branches (e.g., K1/BOTH_RIGHT) remain unconfirmed.  
- The same key/branch may have different rules in other instances.  

**Cited Trajectory:** H19.
