---
name: state-prediction-q06-h02
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**  
- **K1 (G):** When the inspected color (G) is *split* (one card in positions 1–3, one in 4–6), the right G card moves to position 4. (Observed in step H02.1: G40 moved from position 6 → 4.)  
- **K2 (B):** When the inspected color (B) is *split*, the left B card moves to the end (position 6). (Observed in step H02.2: B5 moved from position 1 → 6.)  

**Unresolved Cases:**  
- **K1 (G):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* scenarios.  
- **K2 (B):** Inconsistent behavior when B is *BOTH_RIGHT* (e.g., step H02.3: B5 moved from position 5 → 2, but no clear rule).  
- **K3 (R):** Only one split case observed (step H02.7: R cards at positions 2 and 5), but the outcome (R21 → 3, R37 → 6) lacks sufficient context to infer a rule.  

**Evidence:**  
- Trajectory H02.1 confirms K1’s *split* rule.  
- Trajectory H02.2 confirms K2’s *split* rule.  

**Untested Possibilities:**  
- K2 may have different rules for *BOTH_LEFT* or *BOTH_RIGHT* scenarios.  
- K3’s behavior may depend on the split configuration or other factors.  

**Conclusion:** Apply the observed rules for K1 and K2 when their respective colors are split, but avoid assumptions for other cases.
