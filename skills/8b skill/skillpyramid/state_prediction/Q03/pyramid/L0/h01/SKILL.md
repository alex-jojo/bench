---
name: state-prediction-q03-h01
description: |
  Provisional Skill: Color-Specific Swap Rule
---

### Provisional Skill: Color-Specific Swap Rule

**Supported Rule:**  
Pressing a key with color **C** swaps the two cards of color **C** with the two cards of the **paired color** (e.g., K1: G ↔ R, K2: R ↔ B, K3: B ↔ G). This rule applies when both cards of color **C** are in the **left half** (positions 1–3). If both are in the **right half** (positions 4–6), the same swap occurs but with the right half's paired color cards. If split, the rule is untested.

**Applicability:**  
- **K1 (G):** Swaps G with R.  
- **K2 (R):** Swaps R with B.  
- **K3 (B):** Swaps B with G.  
- **BOTH_LEFT:** Observed in steps 1–2 (K2/R), step 3 (K3/B), and step 6 (K1/G).  
- **BOTH_RIGHT:** Unobserved in this trajectory.  
- **SPLIT:** Unobserved in this trajectory.  

**Evidence from Trajectory H01:**  
- **Step 1 (K2/R):** Initial R cards (positions 1–2) swapped with B cards (positions 5–6), moving B48 to front and B52 to end.  
- **Step 2 (K2/R):** R cards (positions 2–3) swapped with B cards (positions 1 and 6), reordering B52 and B48.  
- **Step 3 (K3/B):** B cards (positions 1–2) swapped with G cards (positions 3–4), moving G17 to position 3.  
- **Step 6 (K1/G):** G cards (positions 3–4) swapped with R cards (positions 2–3), moving R82 to front.  

**Unresolved Cases:**  
- **BOTH_RIGHT:** No steps in the trajectory involved both cards of a color in the right half.  
- **SPLIT:** No steps involved split positions (one card in left, one in right).  
- **Alternative Explanation:** The observed swaps could also involve moving cards to the left/right without pairing, but this is less consistent with the data.  

**Conclusion:**  
The color-specific swap rule is supported by the observed steps, but its validity for **BOTH_RIGHT** and **SPLIT** cases remains untested. The rule explains the trajectory’s changes but requires further validation.
