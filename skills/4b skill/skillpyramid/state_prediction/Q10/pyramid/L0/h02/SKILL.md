---
name: state-prediction-q10-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
When pressing a key, identify the two cards of the assigned color. If both are in the **left half** (positions 1–3):  
- **K2 (B)** moves them to the **right** (e.g., step 2).  
- **K3 (R)** moves them to the **right** (e.g., step 2).  
- **K1 (G)** moves them to the **front** (e.g., step 4).  
If both are in the **right half** (positions 4–6):  
- **K2 (B)** moves them to the **left** (e.g., step 1).  
If split (one in each half): swap them (e.g., step 3).  

**Supported Rules:**  
- **K2 (B)**: Both in right → move to left (step 1).  
- **K3 (R)**: Both in left → move to right (step 2).  
- **K1 (G)**: Both in left → move to front (step 4).  
- **Split**: Swap cards (step 3).  

**Unresolved Cases:**  
- **K1 (G)** and **K3 (R)** have distinct rules for left-half cards, suggesting the effect depends on the key’s color.  
- **K1 (G)**’s rule (move to front) is not consistent with other keys.  

**Evidence Rules Out:**  
- No rule swaps cards regardless of position (e.g., step 1’s B cards are moved, not swapped).  
- No rule applies universally across keys (e.g., K1 and K3 differ).  

**Trajectory ID:** H02.
