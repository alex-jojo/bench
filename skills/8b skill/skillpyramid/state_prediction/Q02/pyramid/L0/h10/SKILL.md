---
name: state-prediction-q02-h10
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K3 (Color R):**  
   - **Both Right (positions 4–6):** Move the left R (earlier position) to the front (position 1), leaving the other R in the right half.  
     *Example:* Initial R positions 4 (R98) and 6 (R93) → After pressing K3, R98 moves to position 1, R93 remains at 6.  

2. **Key K1 (Color B):**  
   - **Split (one in left, one in right):** Swap the two B cards.  
     *Example:* B positions 3 (B64) and 4 (B13) → After pressing K1, B13 moves to position 1, B64 to position 4.  
   - **Both Left (positions 1–3):** Move the right B to the right half.  
     *Example:* B positions 1 (B13) and 2 (B64) → After pressing K1, B13 moves to position 5 (right half).  

**Unresolved Cases:**  
- **Key K1 (Both Right):** No observed case where both B cards are in the right half (positions 4–6).  
- **Key K2 (Color G):** No actions involving K2 in the trajectory; rules cannot be inferred.  

**Applicability:**  
- Rules are derived from the trajectory's steps, where changes in queue states directly reflect the rearrangement logic.  
- Split cases for K1 are resolved by swapping, while both-left cases for K1 involve moving the right B to the right half.  

**Caveats:**  
- Untested scenarios (e.g., K1 both-right, K2 any case) may behave differently.  
- The rules assume consistent behavior for the same key and case across all instances.  

**Cited Trajectory:** H10 (steps 1–4).
