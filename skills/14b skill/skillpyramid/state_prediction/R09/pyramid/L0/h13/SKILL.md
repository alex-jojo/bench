---
name: state-prediction-r09-h13
description: |
  Skill: Button Actions Based on Pair Connectivity
---

### Skill: Button Actions Based on Pair Connectivity

**Rules:**
- **K1 (AB):**  
  - **Add AB** if A and B are **indirectly connected** or **disconnected** (no direct track).  
  - **Remove AB** if A and B are **directly connected** (track exists).  
- **K2 (CD):**  
  - **Add CD** if C and D are **indirectly connected** or **disconnected**.  
  - **Remove CD** if C and D are **directly connected**.  
- **K3 (BE):**  
  - **Add BE** if B and E are **indirectly connected** or **disconnected**.  
  - **Remove BE** if B and E are **directly connected**.  

**Evidence from Trajectory H13:**  
1. **K1 (AB) in Step 1:**  
   - Before: A and B are **indirectly connected** (via C).  
   - Action: **Added AB** (matches rule).  

2. **K2 (CD) in Step 3:**  
   - Before: C and D are **directly connected** (CD exists).  
   - Action: **Removed CD** (matches rule).  

3. **K3 (BE) in Step 5:**  
   - Before: B and E are **disconnected**.  
   - Action: **Added BE** (matches rule).  

**Unresolved Cases:**  
- **Step 2 (K1):**  
  - Before: A and B are **directly connected** (AB exists).  
  - Observed action: **Added DE** (conflict: should have removed AB).  
  - **Possibility:** Data anomaly or misclassification of relationship.  

- **Step 4 (K3):**  
  - Before: B and E are **indirectly connected** (via A-D-E).  
  - Observed action: **Removed BE** (conflict: should have added BE).  
  - **Possibility:** Data anomaly or misclassification of relationship.  

**Conclusion:**  
The rules are supported by consistent steps (H13 Steps 1, 3, 5). Conflicts in Steps 2 and 4 suggest either data errors or untested edge cases. Apply the rules unless evidence contradicts.
