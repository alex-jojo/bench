---
name: state-prediction-q10-h18
description: |
  Skill: Key Press Effects Based on Color Positioning (reused)
---

### Skill: Key Press Effects Based on Color Positioning (reused)

**Rules Supported:**  
1. **K2 (Blue):**  
   - When both blue cards are in positions 1–3 (BOTH_LEFT), press K2 to trigger position-based card rearrangement.  
   - When blue cards are split (SPLIT), press K2 to trigger position-based card rearrangement.  

2. **K3 (Red):**  
   - When both red cards are in positions 1–3 (BOTH_LEFT), press K3 to trigger position-based card rearrangement.  

**Applicability:**  
These rules apply to the observed cases in trajectory H18. Untested scenarios (e.g., BOTH_RIGHT for K2/K3, or SPLIT for K1) may behave differently. The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps (e.g., K2 in step 2) were effective in rearranging cards.  

**Unresolved Cases:**  
- **K1 (Green):** No observations in the trajectory, so its behavior remains unknown.  
- **BOTH_RIGHT for K2/K3:** Not tested in this instance.  
- **SPLIT for K1:** Unexplored, requiring further experimentation.  

**Citation:** Trajectory H18 demonstrates the effects of K2 and K3 under BOTH_LEFT and SPLIT conditions.  

```text
[reuse skill: position-based-card-rearrangement | when: color-specific key press | provides: position-dependent card swaps]
```  

**Workflow**  
1. Identify the color assigned to the pressed key (K2: Blue, K3: Red).  
2. Locate both cards of the target color in the queue.  
3. Determine their position case (BOTH_LEFT, SPLIT).  
4. Trigger the position-based card rearrangement skill with the color and case.  

**Verification**  
- Confirm card positions change according to the position case rule.  
- Ensure the same key-case pair follows the same rearrangement logic.  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue.  
- Does not handle card swaps beyond the defined cases.  
- Assumes consistent behavior for the same key-case pair.
