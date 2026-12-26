---
name: state-prediction-q06-h18
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Observed Rules for Key Actions:**

1. **K1 (Inspects Green):**
   - **SPLIT (one green card in each half):** Swaps positions 4 and 6.  
     *Evidence:* Trajectory H18, Step 2: Before `["G53","R84","R36","G70","B39","B23"]` → After `["G53","R84","R36","B23","B39","G70"]`.
   - **BOTH_LEFT (both green cards in positions 1–3):** Swaps green cards (positions 2 and 3) and moves the first green card (originally at position 2) to position 6.  
     *Evidence:* Trajectory H18, Step 5: Before `["R84","G53","G70","R36","B23","B39"]` → After `["R84","G70","R36","B23","B39","G53"]`.

2. **K2 (Inspects Blue):**
   - **BOTH_RIGHT (both blue cards in positions 4–6):** Swaps positions 2 and 6.  
     *Evidence:* Trajectory H18, Step 3: Before `["G53","R84","R36","B23","B39","G70"]` → After `["G53","G70","R36","B23","B39","R84"]`.

3. **K3 (Inspects Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Moves position 5 to front, then shifts positions 1–4 and 6 accordingly.  
     *Evidence:* Trajectory H18, Step 1: Before `["B39","R84","R36","G70","G53","B23"]` → After `["G53","R84","R36","G70","B39","B23"]`.
   - **SPLIT (one red card in each half):** Moves the red card in the right half (position 6) to front, shifting others right.  
     *Evidence:* Trajectory H18, Step 4: Before `["G53","G70","R36","B23","B39","R84"]` → After `["R84","G53","G70","R36","B23","B39"]`.

**Unresolved Cases:**  
- No evidence for K1 (BOTH_RIGHT), K2 (SPLIT), or K3 (BOTH_RIGHT).  
- The observed rules are provisional and may not hold universally. For example, K3’s BOTH_LEFT rule involves a non-intuitive permutation not tied to inspected colors.  

**Applicability:**  
- Apply the above rules when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the inspected color’s card positions.  
- Avoid assuming these rules apply to unobserved branches or keys.  

**Trajectory Cited:** H18.
