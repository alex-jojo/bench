---
name: state-prediction-q05-h10
description: |
  Skill for Instance Q05
---

### Skill for Instance Q05

**Observed Rules:**

1. **K3 (G):**  
   - **BOTH_LEFT (both Gs in positions 1–3):** Moves the rightmost G in the left half to the end of the queue.  
     - *Example:* Trajectory H10, Step 1: G95 (position 3) → position 6. Step 2: G95 (position 2) → position 6.  
   - **Untested:** Effects when both Gs are in the right half (positions 4–6).  

2. **K1 (B):**  
   - **BOTH_RIGHT (both Bs in positions 4–6):** Moves the first B in the right half to the front.  
     - *Example:* Trajectory H10, Step 3: B58 (position 4) → position 1.  
   - **BOTH_LEFT (both Bs in positions 1–3):** Swaps non-B cards in positions 3 and 5 (speculative, based on Step 5).  
     - *Example:* Trajectory H10, Step 5: R18 (position 3) ↔ G14 (position 5).  
   - **Untested:** Effects when Bs are split (one in left, one in right).  

3. **K2 (R):**  
   - **SPLIT (one R in left, one in right):** Swaps the positions of the two R cards.  
     - *Example:* Trajectory H10, Step 7: R96 (position 2) ↔ R18 (position 5).  
   - **BOTH_RIGHT (both Rs in positions 4–6):** Moves the first R in the right half to position 2.  
     - *Example:* Trajectory H10, Step 6: R96 (position 4) → position 2.  
   - **Untested:** Effects when both Rs are in the left half (positions 1–3).  

**Unresolved Cases:**  
- K3 (G) with both Gs in the right half.  
- K1 (B) with split Bs.  
- K2 (R) with both Rs in the left half.  

**Applicability:**  
- Use the above rules to prioritize key presses based on the current positions of the inspected color's cards.  
- Avoid untested cases (e.g., K3 with Gs in the right) unless forced by the queue state.  

**Cited Trajectory:** H10 (Steps 1–7).
