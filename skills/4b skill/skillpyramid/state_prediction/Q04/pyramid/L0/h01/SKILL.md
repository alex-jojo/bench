---
name: state-prediction-q04-h01
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for key presses are:

1. **K3 (Color: B)**  
   - **Branch: BOTH_LEFT**  
     When both B cards are in positions 1–3, swap their positions.  
     *Example:* Initial queue `["R59", "B54", "B18", ...]` → after K3, `["B18", "R59", "B54", ...]` (B cards swapped).

2. **K2 (Color: G)**  
   - **Branch: SPLIT**  
     When one G card is in positions 1–3 and the other in 4–6, move the right G to the front (position 1) and the left G to the end (position 6).  
     *Example:* Before `["B54", "B18", "R59", "G23", ...]` → after K2, `["G93", "B54", "B18", "R59", "G23", ...]` (right G moved to front, left G to end).

**Unresolved Cases:**  
- The rule for K2 when both G cards are in the left half (BOTH_LEFT) is untested. The trajectory does not include such a case.  
- The exact mechanism for moving G cards in SPLIT branches (e.g., when the right G is in the right half) is not fully validated by the provided evidence.  

**Evidence:**  
- Trajectory H01 confirms that K3 swaps B cards in BOTH_LEFT cases.  
- Trajectory H01 shows K2 moves right G to front and left G to end in SPLIT cases.  
- The goal is achieved through these rules, with the final state matching the target.  

**Conclusion:**  
The rules apply as described, but further testing is needed for edge cases (e.g., BOTH_LEFT for G). The current evidence supports the identified actions.
