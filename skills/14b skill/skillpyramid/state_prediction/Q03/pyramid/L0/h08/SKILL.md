---
name: state-prediction-q03-h08
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rule (Split Case):**  
When pressing a key associated with a color that is **split** (one card in the left half, one in the right half), **swap the leftmost card of that color with the leftmost non-colored card in the left half**.  

**Evidence from Trajectory H08:**  
- **Step 2 (K1, G split):** G14 (position 3) swaps with B20 (position 1).  
- **Step 6 (K1, G split):** G27 (position 3) swaps with R94 (position 1).  
- **Step 7 (K2, R split):** R94 (position 3) swaps with G27 (position 1).  

**Unresolved Cases:**  
- **BOTH_LEFT and BOTH_RIGHT:** No consistent pattern observed for these cases in this trajectory. For example, K1 (G) in **step 4** (BOTH_LEFT) swaps G14 (position 1) with R94 (position 5), but the rule for this case remains untested.  
- **Other Keys:** Effects of K2 and K3 in BOTH_LEFT/BOTH_RIGHT cases are not determined here.  

**Application:**  
Use the **split-case rule** for K1, K2, K3 when their assigned color is split. For other configurations, further evidence is needed.  

**Trajectory ID:** H08  
**Observations:** Confirmed split-case behavior for G, R, and B.
