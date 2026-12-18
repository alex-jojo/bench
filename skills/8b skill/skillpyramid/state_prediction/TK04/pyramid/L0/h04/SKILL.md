---
name: state-prediction-tk04-h04
description: |
  Skill: Valve Delta Rules from Trajectory H04
---

### Skill: Valve Delta Rules from Trajectory H04

**Supported Rules:**

1. **Valve V2 (B & C):**
   - **EQUAL (B == C):** Delta = [0, +1, +1, 0]  
     *Example:* Step 1 (B=6, C=6 → B and C both increase by 1).
   - **HIGH (B > C):** Delta = [ +1, -1, +1, 0 ]  
     *Example:* Step 5 (B=6, C=5 → B decreases by 1, C increases by 1, A increases by 1).
   - **LOW (B < C):** Delta = [0, 0, 0, +1]  
     *Example:* Step 7 (B=5, C=7 → D increases by 1).

2. **Valve V3 (C & D):**
   - **HIGH (C > D):** Delta = [0, -1, 0, +1]  
     *Example:* Step 2 (C=7, D=5 → B decreases by 1, D increases by 1).
   - **LOW (C < D):** Delta = [ +1, 0, +1, -1 ]  
     *Example:* Step 6 (C=6, D=8 → A increases by 1, C increases by 1, D decreases by 1).

3. **Valve V1 (A & B):**
   - **HIGH (A > B):** Delta = [ +1, 0, -1, +1 ]  
     *Example:* Step 3 (A=10, B=6 → A increases by 1, B remains, C decreases by 1, D increases by 1).
   - **EQUAL (A == B):** *Unresolved* (no observed case in trajectory).
   - **LOW (A < B):** *Unresolved* (no observed case in trajectory).

**Unresolved Cases:**  
- **V1 EQUAL/LOW** and **V3 EQUAL** comparison cases lack data from the trajectory. These remain untested possibilities.  
- **V2 EQUAL** is confirmed, but **V2 LOW** and **V3 HIGH** are supported by observed steps.  

**Observations:**  
- The trajectory successfully reaches the goal using the budget, validating the rules for V1 (HIGH), V2 (EQUAL, HIGH, LOW), and V3 (HIGH, LOW).  
- No evidence contradicts these rules, but alternative explanations for unresolved cases are possible.  

**Applicability:**  
These rules are valid for the given trajectory and can guide future steps in similar scenarios. Unresolved cases require further experimentation.
