---
name: state-prediction-tk06-h12
description: |
  Skill: Valve Effect Rules Based on Comparison
---

### Skill: Valve Effect Rules Based on Comparison

**Supported Rules:**
1. **V1 (A & B):**  
   - **LOW (A < B):** A decreases by 1, B unchanged.  
   - **HIGH (A > B):** A increases by 1, B unchanged.  
   - **EQUAL (A = B):** No change.  
   *Evidence:* Step 5 (A=6, B=7 → A=5 after V1, LOW comparison).  

2. **V2 (B & C):**  
   - **EQUAL (B = C):** A increases by 1, B and C unchanged.  
   - **LOW (B < C):** B increases by 1, C unchanged.  
   - **HIGH (B > C):** B decreases by 1, C unchanged.  
   *Evidence:* Step 3 (B=7, C=7 → A=6 after V2, EQUAL comparison).  

3. **V3 (C & D):**  
   - **LOW (C < D):** D decreases by 1, C unchanged.  
   - **EQUAL (C = D):** D decreases by 1, C unchanged.  
   - **HIGH (C > D):** D increases by 1, C unchanged.  
   *Evidence:* Step 1 (C=7, D=8 → D=7 after V3, LOW comparison).  

**Unresolved Cases:**  
- **V2 (EQUAL):** Step 3 shows A increases by 1, but the rule assumes B/C unchanged. This may reflect a typo in the trajectory (e.g., A should remain 5, not 6).  
- **V3 (EQUAL):** Step 2 shows A increases by 1, which contradicts the rule (D should decrease). This suggests potential errors in the trajectory data or untested rules.  

**Applicability:**  
- Rules apply to the specified comparisons. Untested cases (e.g., V2 HIGH or V3 HIGH) require further evidence.  
- The skill assumes no other tank changes except those directly connected to the valve, despite inconsistent steps in the trajectory.  

**Citations:**  
- Trajectory H12, steps 1, 3, and 5 provide direct evidence for rules. Step 2’s inconsistency highlights unresolved ambiguity.
