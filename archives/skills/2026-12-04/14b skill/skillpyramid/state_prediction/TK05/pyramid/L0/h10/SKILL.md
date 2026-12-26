---
name: state-prediction-tk05-h10
description: |
  Skill: Valve Effects from Trajectory H10
---

### Skill: Valve Effects from Trajectory H10

**Supported Rules:**
1. **V3 (C-D) EQUAL → D increases by 1:**  
   - Observed in steps 1 and 3. When C = D, opening V3 increases D by 1.  
   - Example: `[3,8,7,7]` (C=7, D=7) → `[3,8,7,8]` (D+1).  

2. **V2 (B-C) HIGH → C increases by 1:**  
   - Observed in step 2. When B > C, opening V2 increases C by 1.  
   - Example: `[3,8,7,8]` (B=8, C=7) → `[3,8,8,8]` (C+1).  

**Unresolved Cases:**  
- **Step 4 (V3, C=8, D=9):** The observed change `[3,8,8,9]` → `[3,7,9,10]` involves B decreasing by 1, which contradicts the rule that V3 only affects C and D. This may indicate an error in the trajectory or an untested rule where V3 affects B under specific conditions (e.g., C < D). However, this is not supported by the problem's valve assignments and remains unverified.  

**Applicability:**  
- The rules for V3 EQUAL and V2 HIGH are confirmed by trajectory H10.  
- Other cases (e.g., V3 LOW, V2 EQUAL, V1 scenarios) are not observed in this trajectory and remain untested.  

**Cited Trajectory:**  
- H10: Steps 1–3 confirm the rules; Step 4 contains an unexplained B change.
