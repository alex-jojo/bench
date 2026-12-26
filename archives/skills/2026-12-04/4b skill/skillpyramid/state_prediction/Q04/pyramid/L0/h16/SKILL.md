---
name: state-prediction-q04-h16
description: |
  Provisional Skill: Key Press Rearrangement Rules
---

```markdown
### Provisional Skill: Key Press Rearrangement Rules

**Rules Supported by Observations:**
1. **BOTH_LEFT (cards in first half):**  
   - When the two cards of the key's color are in positions 1–3, the **second half (positions 4–6)** is rotated **left by one** (first element moves to end).  
   - **Example:** Pressing K1 (Red) with BOTH_LEFT rotates the second half of the queue.  

2. **SPLIT (cards in opposite halves):**  
   - When one card is in the first half and one in the second, the **first half card is moved to the second half** (specifically, to the position after the second half card).  
   - **Example:** Pressing K2 (Green) with SPLIT moves the first half Green card (G27) to the second half.  

3. **BOTH_RIGHT (cards in second half):**  
   - Untested possibility. If both cards are in positions 4–6, the **first half (positions 1–3)** is rotated **right by one** (last element moves to front).  

**Unresolved Cases:**
- **BOTH_RIGHT** behavior is not observed in the provided trajectory, so the rule remains untested.  
- **SPLIT** movement for the second half card (e.g., G98 in step 1) is not explicitly defined, but it is assumed to remain in place.  

**Applicability:**  
- The rules apply consistently for observed cases (BOTH_LEFT and SPLIT).  
- **BOTH_RIGHT** is hypothesized but not validated by the given data.  

**Terminal Outcome:**  
- The goal queue was not reached within the budget (reward = 0).  
- Correct steps (e.g., rotating the second half) may have contributed to the failure, but the exact sequence to reach the goal remains untested.  
```
