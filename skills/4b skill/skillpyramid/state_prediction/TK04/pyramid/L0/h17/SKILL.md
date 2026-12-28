---
name: state-prediction-tk04-h17
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H17, the following rules are established:  

1. **Valve V2**  
   - **Comparison: EQUAL (B = C)** → Delta: `[0, +1, +1, 0]` (B and C increase by 1, others unchanged).  
   - **Comparison: HIGH (B > C)** → Delta: `[1, -1, +1, 0]` (A increases by 1, B decreases by 1, C increases by 1, D unchanged).  

2. **Valve V1**  
   - **Comparison: HIGH (A > B)** → Delta: `[+1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1, B unchanged).  

**Unverified Cases:**  
- **Valve V2** in **LOW (B < C)**: No evidence in the trajectory.  
- **Valve V1** in **EQUAL (A = B)** or **LOW (A < B)**: No evidence.  
- **Valve V3** (C and D): No steps in the trajectory.  

**Observations:**  
- The rules for V2 and V1 in specific comparison cases are confirmed by the trajectory.  
- The budget was exhausted (reward 0), but individual steps followed the inferred rules.  
- No contradictions in the steps, but untested cases (e.g., V2 LOW, V1 EQUAL/LOW, V3) remain unresolved.  

**Reservations:**  
- Rules for untested cases cannot be generalized.  
- The delta for V2 in HIGH case affects all tanks, not just B and C, as per the problem's "four-tank change" rule.
