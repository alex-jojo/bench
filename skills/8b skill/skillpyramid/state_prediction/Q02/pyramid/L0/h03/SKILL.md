---
name: state-prediction-q02-h03
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q02
---

### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**

1. **K3 (Red, R):**
   - **BOTH_LEFT:** Move both red cards to the front, swapping their order.  
     *Example:* In trajectory H03, pressing K3 on `["R84","G64","R30",...]` (positions 1 and 3) results in `["R30","R84",...]` (positions 1 and 2).  
     *Unresolved:* When red cards are in positions 2 and 3 (BOTH_LEFT), pressing K3 moves the first card (non-red) to the front, suggesting a potential rule to swap with the first card. Further evidence is needed.

2. **K1 (Blue, B):**
   - **BOTH_RIGHT:** Move both blue cards to the front, but their positions shift to the first half (positions 1-3).  
     *Example:* Pressing K1 on `["G64","R30","R84","B65",...]` (positions 4 and 6) results in `["G64","R30","B65",...]` (positions 3 and 5).  
     *Unresolved:* When blue cards are in split positions (e.g., positions 3 and 5), the rule for rearrangement is unclear. Further observations are required.

3. **K2 (Green, G):**
   - **BOTH_LEFT:** Move the green cards to the end, leaving one in the first position.  
     *Example:* Pressing K2 on `["G98","G64",...]` (positions 1 and 2) results in `["G98",..., "G64"]` (positions 1 and 6).  
     *Unresolved:* The exact mechanism for splitting the green cards into first and last positions requires additional testing.

**Observations:**
- The terminal reward (reward=1) in trajectory H03 confirms the goal state was achieved using these rules.  
- Unresolved cases (e.g., K3 on BOTH_LEFT with overlapping positions) may require further data to validate.  

**Citations:**  
- Trajectory H03: Steps 1–6 demonstrate the observed rules and terminal success.  

**Unresolved Cases:**  
- K3's behavior when red cards are in the middle (e.g., positions 2 and 3) or split positions.  
- K1's rule for split blue card positions (e.g., positions 3 and 5).  
- K2's exact mechanism for splitting green cards into first and last positions.  

This skill applies to the instance Q02, based on the provided trajectory and public task context.
