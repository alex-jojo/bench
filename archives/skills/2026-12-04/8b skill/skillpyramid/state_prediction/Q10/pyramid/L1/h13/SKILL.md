---
name: state-prediction-q10-h13
description: |
  Skill: **K2 Split Rearrangement Rule** using position-based card rearrangement
---

### Skill: **K2 Split Rearrangement Rule**  
**Applicability:** When pressing **K2** (color B) and the two B cards are in a **SPLIT** configuration (one in the left half, one in the right half), apply the position-based card rearrangement rule for the split case.  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K2: B)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both B cards in the queue.  
2. Determine their position case: **SPLIT** (one in 1–3, one in 4–6).  
3. [reuse skill: position-based-card-rearrangement | when: split | provides: position-dependent card swaps]  
   - This delegates to the general rule for split cases, which moves the left card to the right half (positions 4–6) and leaves the right card in place.  

**Verification**  
- Confirm card positions change according to the split rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two B cards in the queue  
- Assumes consistent behavior for the same key-case pair  
- Does not handle edge cases where split occurs with left card in position 1 or right card in position 6  

**Output**  
- Updated queue state with cards rearranged per the position case rule
