---
name: state-prediction-q12-h16
description: |
  Provisional Skill: Key Press Effects Based on Color Positioning
---

### Provisional Skill: Key Press Effects Based on Color Positioning

**Supported Rules:**
1. **K2 (Green) when Split**: Pressing K2 when both G cards are split (one in left half, one in right half) swaps the two B cards.  
   - *Observed in Step 1*: Initial G cards at positions 2 (left) and 4 (right). After pressing K2, B cards (positions 3 and 6) swapped places.  
   - *Observed in Step 7*: G cards split (positions 1 and 6), pressing K2 moved G43 to position 3 (left), aligning both G cards in the left half.  

2. **K1 (Blue) when Both in Right**: Pressing K1 when both B cards are in the right half (positions 4–6) moves one B card to the left half.  
   - *Observed in Step 2*: B cards at positions 3 (left) and 6 (right). Pressing K1 shifted B85 to position 5 (right), splitting the B cards.  
   - *Observed in Step 3*: B cards split (positions 3 and 5), pressing K1 further rearranged them.  

3. **K3 (Red) when Both in Left**: Pressing K3 when both R cards are in the left half (positions 1–3) has no effect on the queue.  
   - *Observed in Step 5*: R cards at positions 1 and 3. Pressing K3 left the queue unchanged.  

**Unresolved Cases:**  
- **K1 when Split**: The effect of pressing K1 when B cards are split (e.g., positions 3 and 5) is not fully determined. Step 3 and Step 4 show partial rearrangements but no clear pattern.  
- **K2 when Both in Left/Right**: The effect of pressing K2 when G cards are both in left or right halves is untested.  

**Applicability:**  
- Use **K2** to swap B cards when G is split.  
- Use **K1** to move B cards from right to left when both are in right.  
- Avoid **K3** when both R cards are in left (no effect).  

**Citations:**  
- Trajectory H16, Steps 1–7.  
- Goal achieved via K2 (Step 7) aligning G cards in left half.  

**Note:** These rules are derived from observed effects in this instance and may not generalize to other states.
