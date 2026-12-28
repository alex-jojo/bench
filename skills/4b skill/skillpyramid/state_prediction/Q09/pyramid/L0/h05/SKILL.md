---
name: state-prediction-q09-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for keys K1, K2, and K3 are as follows:  

- **K3 (G):** When both G cards are in the **left half (positions 1–3)**, they are **moved to the right half (positions 4–6)**.  
- **K2 (B):** When B cards are **split (one in left, one in right)**, they **remain in their original positions**.  
- **K1 (R):** When R cards are **split (one in left, one in right)**, the **left R card is moved to the left half**, while the right R card stays in the right half.  

**Supported Rules:**  
- **K3 (G):** Both_LEFT → RIGHT.  
- **K2 (B):** SPLIT → No change.  
- **K1 (R):** SPLIT → Left R moves to left half.  

**Unresolved Cases:**  
- The rule for K2 (B) when both cards are in the right half (BOTH_RIGHT) is untested.  
- The rule for K1 (R) when both cards are in the right half (BOTH_RIGHT) is untested.  

**Evidence:**  
- Trajectory H05 confirms K3 moves G cards from left to right.  
- Trajectory H05 confirms K2 leaves B cards unchanged when split.  
- Trajectory H05 confirms K1 moves the left R to the left half when split.  

**Terminal Outcome:**  
The goal was not reached (reward 0), indicating the rules do not guarantee reaching the target state within the budget.
