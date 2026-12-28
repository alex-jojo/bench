---
name: state-prediction-q06-h09
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for the keys are as follows:  
- **K1 (G)**:  
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, they are swapped with the last two positions (positions 4 and 6).  
  - **SPLIT**: When one G card is in the left half and one in the right, they are swapped with the first and last positions.  
- **K2 (B)**:  
  - **SPLIT**: When one B card is in the left half and one in the right, they are swapped with the first and last positions.  
- **K3 (R)**:  
  - **BOTH_LEFT**: When both R cards are in positions 1–3, they are swapped with the third and fifth positions.  

**Supported Rules:**  
- **SPLIT** for K1, K2, and K3: Swap the two cards of the key's color when split.  
- **BOTH_LEFT** for K3: Move the two R cards to positions 3 and 5.  
- **BOTH_RIGHT** for K1: Swap G cards with positions 4 and 6.  

**Unresolved Cases:**  
- The **BOTH_RIGHT** rule for K1 is ambiguous in step 2, as the G cards remain in positions 4 and 5, but the queue changes. This could indicate a no-op or an untested possibility.  
- The **BOTH_LEFT** rule for K3 in step 1 involves moving B4 (blue) to position 1, which is not part of the R cards, suggesting an untested interaction between key actions and other cards.  

**Evidence from Trajectory H09:**  
- The final goal is achieved via K3 (R) in the last step, confirming the **BOTH_LEFT** rule for K3.  
- SPLIT actions for K1 and K2 consistently swap the two cards, validating the **SPLIT** rule.  
- The **BOTH_RIGHT** rule for K1 in step 2 is unverified due to conflicting observations.  

**Conclusion:**  
The rules for SPLIT and K3's BOTH_LEFT are supported by the trajectory. The **BOTH_RIGHT** rule for K1 remains untested and may require further data.

# Card Rearrangement Based on Branch  

## Purpose  
Apply standardized card rearrangement logic based on key color and position cases to achieve target states.  

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.  

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. Identify both cards of the color in the current queue  
2. Determine their positions:  
   - BOTH_LEFT: Both in positions 1–3  
   - BOTH_RIGHT: Both in positions 4–6  
   - SPLIT: One in each half  
3. Apply corresponding action:  
   - BOTH_LEFT/BOTH_RIGHT: Swap cards between halves  
   - SPLIT: Move right card to left/right half based on key color  
4. Generate new queue state by rearranging cards according to the action  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.

[reuse skill: card-rearrangement-based-on-branch | when: key press and color branch determined | provides: standardized card rearrangement logic]
