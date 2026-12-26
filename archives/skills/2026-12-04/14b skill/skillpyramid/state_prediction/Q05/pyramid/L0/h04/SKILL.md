---
name: state-prediction-q05-h04
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K3 (G) - Split Case:**  
   When both G cards are split (one in positions 1–3, one in 4–6), pressing **K3** swaps their positions across the halves. For example, G77 (position 3) and G86 (position 5) → G77 moves to position 1, G86 to position 4. Subsequent presses continue this pattern, gradually moving the G cards toward the left half.  
   - *Evidence:* Steps 1–3 of trajectory **H04**.

2. **K2 (R) - Split Case:**  
   When both R cards are split, pressing **K2** swaps their positions between the halves. For example, R79 (position 2) and R16 (position 5) → R16 moves to position 2, R79 to position 5.  
   - *Evidence:* Step 4 of **H04**.

3. **K1 (B):**  
   - **BOTH_RIGHT Case:** When both B cards are in positions 4–6, pressing **K1** moves the leftmost B to the front. For example, B26 (position 4) and B22 (position 6) → B26 moves to position 1.  
   - **SPLIT Case:** When B cards are split (one in positions 1–3, one in 4–6), pressing **K1** swaps their positions. For example, B26 (position 1) and B22 (position 6) → B22 moves to position 5, B26 to position 6.  
   - *Evidence:* Steps 5–6 of **H04**.

**Unresolved Cases:**  
- **K1 (B):** Effects when both B cards are in the left half (positions 1–3) are untested.  
- **K2 (R):** Effects when both R cards are in the same half (BOTH_LEFT or BOTH_RIGHT) are untested.  
- **K3 (G):** Effects when both G cards are in the same half (BOTH_LEFT or BOTH_RIGHT) are untested.  

**Applicability:**  
This skill applies to the observed cases in **H04**. Other scenarios (e.g., untested cases above) require further evidence.
