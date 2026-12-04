---
name: state-prediction-q05-h11
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**

1. **K1 (B inspection):**  
   - **When both blue cards are in positions 4–6 (BOTH_RIGHT):**  
     Move the leftmost blue in the right half to position 1.  
     *Example:* Trajectory H11, step 1: `["G80","G57","R63","B40","R74","B44"]` → `["B40","G80","G57","R63","R74","B44"]` (B40 at position 4 → position 1).  

2. **K2 (R inspection):**  
   - **When both red cards are in positions 4–6 (BOTH_RIGHT):**  
     Swap the leftmost red in the right half with the card in position 2.  
     *Example:* Trajectory H11, step 2: `["B40","G80","G57","R63","R74","B44"]` → `["B40","R63","G57","G80","R74","B44"]` (R63 at position 4 ↔ G80 at position 2).  
   - **When both red cards are in positions 1–3 (BOTH_LEFT):**  
     Move the leftmost red to position 2 and the rightmost red to position 4.  
     *Example:* Trajectory H11, step 4: `["R74","B40","R63","G57","G80","B44"]` → `["B44","R74","B40","R63","G57","G80"]` (R74 at position 1 → 2; R63 at position 3 → 4).  

3. **K3 (G inspection):**  
   - **When green cards are split (one in positions 1–3, one in 4–6):**  
     Swap the left green (in positions 1–3) with the card in position 1.  
     *Example:* Trajectory H11, step 3: `["B40","R63","G57","G80","R74","B44"]` → `["R74","B40","R63","G57","G80","B44"]` (G57 at position 3 ↔ R74 at position 1).  

**Unresolved Cases:**  
- K1: Effects when blues are split or both in the left (positions 1–3).  
- K3: Effects when both greens are in the left or right.  
- K2: Effects when reds are split (one in positions 1–3, one in 4–6).  

**Evidence-Based Applicability:**  
- Rules 1–3 are supported by trajectory H11.  
- Unresolved cases remain untested and may have alternative explanations.  

**Caveat:**  
A single example cannot establish universal rules. Further testing is required for unobserved cases.
