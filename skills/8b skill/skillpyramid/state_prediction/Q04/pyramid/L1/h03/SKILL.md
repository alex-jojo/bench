---
name: state-prediction-q04-h03
description: |
  Key Press Effects Based on Color Positioning with SPLIT Case Delegation
---

### Provisional Skill: Key Press Effects Based on Color Positioning with SPLIT Case Delegation

**Supported Rules:**
1. **K1 (Red) - BOTH_LEFT (both red cards in positions 1–3):**  
   - **Effect:** Swaps the two green cards (G19 and G75) between positions 4 and 6.  
   - **Applicability:** Observed in step 1 of trajectory H03, where pressing K1 moved G19 (position 4) to position 6 and B81 (position 6) to position 4, indirectly affecting green cards.  
   - **Unresolved:** The direct effect on red cards (positions 1 and 3) remains unchanged, suggesting the rule may involve swapping non-red cards or a secondary mechanism.

2. **K2 (Green) - SPLIT (one green card in positions 1–3, one in 4–6):**  
   ```text
   [reuse skill: split-case-right-to-left | when: K2 pressed in SPLIT configuration | provides: right card relocation]
   ```  
   - **Effect:** Delegated to `split-case-right-to-left` for consistent SPLIT case handling.  
   - **Applicability:** Observed in steps 2–4 of trajectory H03, where pressing K2 repeatedly adjusted green and blue card positions.  
   - **Unresolved:** The exact rearrangement (e.g., swapping with blue cards or shifting within the queue) remains ambiguous.  

**Untested Possibilities:**  
- Pressing K1 might indirectly affect green or blue cards when reds are in the left half, but this requires further validation.  

**Evidence Rules Out:**  
- Direct swapping of red cards by K1 in BOTH_LEFT cases (no change in red positions in step 1).  
- K2’s effect is not limited to green cards alone, as blue cards are also moved.  

**Unresolved Cases:**  
- The exact rearrangement rules for K1 (BOTH_LEFT) and K2 (SPLIT) remain unclear.  
- The terminal reward of 0 suggests the sequence did not achieve the goal, but the steps may still contain valid individual actions.  

**Trajectory Reference:**  
- **H03:** Demonstrates K1 and K2 effects on green and blue cards, with no direct red card movement in K1’s BOTH_LEFT case.
