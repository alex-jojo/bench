---
name: state-prediction-tk08-h14
description: |
  Skill: Valve Action Effects from Trajectory H14
---

### Skill: Valve Action Effects from Trajectory H14

**Supported Rules from Observations:**
1. **V2 (B vs C) - HIGH (B > C):**  
   - **Delta:** `[-1, +1, -1, 0]`  
   - **Evidence:** Steps 1, 2, and 5 in H14 show consistent changes when B > C (e.g., `[6,5,4,5]` → `[5,6,3,5]`).

2. **V3 (C vs D) - LOW (C < D):**  
   - **Delta:** `[-1, 0, -1, +1]`  
   - **Evidence:** Step 3 in H14 (`[4,7,2,5]` → `[3,7,1,6]`) confirms this pattern.

3. **V1 (A vs B) - LOW (A < B):**  
   - **Delta:** `[0, -1, 0, +1]`  
   - **Evidence:** Step 5 in H14 (`[2,8,0,6]` → `[2,7,0,7]`) matches this rule.

**Unresolved Cases:**  
- No observations test **V1 (HIGH: A > B)**, **V2 (EQUAL: B = C)**, or **V3 (EQUAL: C = D)**. These remain unconfirmed and could yield different deltas.  

**Applicability:**  
- The rules above apply **only** to the comparison cases observed in H14. Other scenarios require further testing.  

**Caveat:**  
- A single trajectory cannot establish "always" or "never" rules. For example, V2's HIGH case might behave differently in other contexts.  

**Trajectory ID:** H14  
**Observations:** Confirmed deltas for V2 (HIGH), V3 (LOW), and V1 (LOW). Untested cases include other comparison states for these valves.
