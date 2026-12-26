---
name: state-prediction-q12-h19
description: |
  Skill: Color-Specific Rearrangement via Key Presses
---

### Skill: Color-Specific Rearrangement via Key Presses  
**Rules:**  
- **Same Half (Both Left or Both Right):** Pressing the key for a color swaps the two cards of that color.  
- **Split (One Left, One Right):** Pressing the key moves the left card to the right half (position 4–6), leaving the right card unchanged.  

**Applicability:**  
- **K1 (Blue):** Effective when both B cards are in the same half (e.g., step 3: swapped B81 and B56 in the right half).  
- **K2 (Green):** Effective when both G cards are in the same half (e.g., step 2: swapped R35 and R88 in the left half). When split (e.g., step 1 and 4), the left G card moves to the right.  
- **K3 (Red):** Effective when both R cards are in the same half (e.g., step 2).  

**Unresolved Cases:**  
- **Split Scenario Ambiguity:** Step 1 shows G cards moving to non-symmetric positions (G40 to position 2, G83 to 6), which may imply additional rules (e.g., ordering within the half).  
- **No Effect in Right Half for B:** Step 3 and 5 show B cards in the right half remaining unchanged despite pressing K1, contradicting the "swap if same half" rule.  

**Evidence:**  
- **Step 2 (K3 on R):** Swapped R35 and R88 in the left half.  
- **Step 4 (K2 on G):** Moved G40 (left) to position 5, leaving G83 (right) unchanged.  
- **Step 3 (K1 on B):** No change for B cards in the right half, suggesting the rule may not apply universally.  

**Caveats:**  
- The "swap if same half" rule is supported by step 2 but contradicted by step 3.  
- The "split → move left to right" rule is inferred from steps 1 and 4 but lacks explicit confirmation.  

**Example:**  
Trajectory H19 demonstrates that K2 (G) swaps cards in the same half (step 2) and moves the left card to the right when split (step 4). However, K1 (B) does not swap cards in the right half (steps 3 and 5), indicating potential exceptions.
