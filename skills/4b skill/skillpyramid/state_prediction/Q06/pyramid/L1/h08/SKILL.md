---
name: state-prediction-q06-h08
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for the keys are as follows:  
- **K1 (G):** When both G cards are in the left half (positions 1–3), the right G card moves to the end (position 6). When split (one G in left, one in right), both G cards are moved to the right half (positions 4–6).  
- **K3 (R):** When split (one R in left, one in right), the left R moves to the next available left position (e.g., position 3), and the right R moves to the end (position 6).  
- **K2 (B):** When both B cards are in the right half (positions 4–6), they are swapped with the leftmost two positions (positions 1–2).  

**Supported Rules:**  
- **K1 (G):**  
  - `BOTH_LEFT`: Right G card → end.  
  - `SPLIT`: Both G cards → right half.  
- **K3 (R):**  
  - `SPLIT`: Left R → next left position; right R → end.  
- **K2 (B):**  
  - `BOTH_RIGHT`: Swap with leftmost two positions.  

**Unresolved Cases:**  
- The rule for K2 (B) when both cards are in the right half (step 3) does not align with the observed outcome, as the B cards remain in the right half. This suggests an alternative explanation or an exception.  
- The exact mechanism for K1 (G) when split (step 4) is ambiguous, as the G cards are moved to the right half without clear swapping.  

**Evidence:**  
- Trajectory H08 confirms the rules for K1 and K3 in split and left cases.  
- The K2 rule for both-right is inconsistent with the observed outcome, requiring further testing.  

**Conclusion:**  
The rules are supported by the majority of steps, but exceptions exist for K2 (B) and K1 (G) in split cases, indicating potential alternative explanations or incomplete patterns.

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
3. [reuse skill: card-rearrangement-based-on-branch | when: key pressed and branch determined | provides: rearranged queue state]  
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
