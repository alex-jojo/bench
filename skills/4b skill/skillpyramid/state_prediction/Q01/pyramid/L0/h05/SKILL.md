---
name: state-prediction-q01-h05
description: |
  Skill: Key Press Swaps Target Color Cards
---

### Skill: Key Press Swaps Target Color Cards  
**Rules Supported:**  
- **Key Press Action:** When a key (K1, K2, or K3) is pressed, the two cards of the color assigned to the key are **swapped**.  
- **Color Assignment:**  
  - **K1** → Red (R)  
  - **K2** → Blue (B)  
  - **K3** → Green (G)  
- **Rearrangement Rule:** The two cards of the target color are swapped regardless of their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

**Applicability:**  
- **Step 1 (K2):** Swapped B cards (B23 ↔ B74).  
- **Step 2 (K1):** Swapped R cards (R29 ↔ R97).  
- **Step 3 (K3):** Swapped G cards (G47 ↔ G64).  
- **Step 4 (K2):** Swapped B cards (B23 ↔ B74), though the final positions (B74 in position 2, B23 in position 6) suggest a non-trivial rearrangement.  

**Unresolved Cases:**  
- **Step 4:** The B cards were in the same half (positions 2 and 3) but were moved to split positions (2 and 6). This contradicts the "swap" rule, suggesting an alternative rule (e.g., moving to the right half). However, the evidence from the first three steps strongly supports the "swap" rule.  

**Tested Possibility:**  
- The rule "swap the two cards of the target color" is validated in Steps 1–3. Step 4 may involve an exception or additional rule not explicitly stated.  

**Untested Possibility:**  
- The rule might vary based on the positions of other cards or the key’s state (e.g., moving cards to the right half when in the left). However, this is not confirmed by the provided trajectory.  

**Terminal Outcome:**  
- The goal queue was achieved within the budget (4 steps), confirming that the swapping rule leads to the correct configuration.
