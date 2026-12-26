---
name: state-prediction-q10-h09
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Observed Rules:**

1. **K2 (Blue):**  
   - **BOTH_RIGHT**: When both blue cards are in positions 4–6, the first blue card (leftmost in the right half) moves to position 1, and the rest shift right.  
     - *Evidence*: Trajectory H09, Step 1: `["G68","R81","G98","B6","B42","R3"]` → `["B6","G68","R81","G98","B42","R3"]`.  
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, swap the green cards in positions 3 and 5.  
     - *Evidence*: Trajectory H09, Step 3: `["B42","B6","G68","R81","G98","R3"]` → `["B42","B6","G98","R81","G68","R3"]`.  

2. **K3 (Red):**  
   - **SPLIT**: When red cards are split (one in positions 1–3, one in 4–6), swap the red card in the right half (position 6) with position 2.  
     - *Evidence*: Trajectory H09, Step 4: `["B42","B6","G98","R81","G68","R3"]` → `["B42","R3","G98","R81","G68","B6"]`.  

**Unresolved Cases:**  
- K3’s behavior when reds are split but not in position 6 (e.g., Step 2 of H09, where reds were at positions 3 and 6 but no swap occurred). This suggests the rule may depend on additional factors (e.g., relative positions or other card interactions).  
- K2’s behavior when blues are split (untested in this trajectory).  

**Applicability:**  
This skill applies to the observed conditions in H09. Use K2 to move blue cards to the front when both are in the right, and K3 to swap red cards between positions 2 and 6 when split. Avoid assuming general rules for untested scenarios.  

**Trajectory Cited:** H09.
