---
name: multi-select-gb03-r04
description: |
  Skill: Gift Box Packing Rules (Provisional)
---

### Skill: Gift Box Packing Rules (Provisional)  
**Applicability:**  
- **Item `f` (Extra cushioning pad):** Required **if** `gift_wrap` is true.  
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
- **Item `a` (Tea) and `b` (Cookies):** Always included in the box (no explicit attribute dependency observed).  
- **Items `d`, `e`, `x`, `y`:** No conclusive evidence for inclusion conditions in this trajectory.  

**Procedure:**  
1. Pack `a` and `b` unconditionally.  
2. Pack `f` if `gift_wrap` is true.  
3. Pack `c` if `birthday` is true.  
4. Seal only when the box contains exactly the required items (as per the above rules).  

**Unresolved Uncertainty:**  
- **Items `d`, `e`, `x`, `y`:** No observed inclusion in this trajectory. May depend on attributes not tested here (e.g., `member`, `first_order`, `courier`).  
- **Items `a` and `b`:** While included in this case, their inclusion might depend on untested conditions (e.g., `gift_wrap` or other attributes).  

**Evidence:**  
- **Trajectory R04:** `gift_wrap` and `birthday` were both true. The box included `a`, `b`, and `f`, but not `c`, leading to `task_success` false. This suggests `c` is required when `birthday` is true, but the episode failed to include it.  
- **Untested Possibility:** `c` might require additional conditions (e.g., `gift_wrap` also being true).  
- **Rule Out:** `c` is not required when `birthday` is false (no evidence in this trajectory).  

**Note:** This skill is provisional and must be validated against additional trajectories.
