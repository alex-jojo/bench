---
name: state-prediction-q08-h20
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

1. **K1 (G):**
   - **Split (one G in left half, one in right half):**  
     Move the **right G** to the **front** (position 1), and the **front card** moves to the **previous position of the right G**.  
     *Example:* Trajectory H20, step 6: G11 (position 4) moves to front; R51 (position 1) moves to position 4.
   - **Both Left (both G cards in positions 1–3):**  
     Move the **right G** (position 3) to **position 6**, and the card from **position 4** moves to **position 3**.  
     *Example:* Trajectory H20, step 7: G25 (position 3) moves to 6; R51 (position 4) moves to 3.

2. **K2 (R):**
   - **Split (positions 2 and 5):**  
     Move the **left R** (position 2) to **position 6**, and the **right R** (position 5) to **position 4**.  
     *Example:* Trajectory H20, step 3: R51 (position 2) → 6; R99 (position 5) → 4.
   - **Split (positions 4 and 6):**  
     Swap **positions 3 and 5**.  
     *Example:* Trajectory H20, step 4: B89 (position 3) ↔ G11 (position 5).

3. **K3 (B):**
   - **Split (positions 3 and 6):**  
     Move the **right B** (position 6) to **front**, and the **left B** (position 3) to **position 4**.  
     *Example:* Trajectory H20, step 1: B89 (position 6) → 1; B16 (position 3) → 4.

**Unresolved Cases:**
- **K3 (B) with split (positions 2 and 5):**  
  The effect observed in Trajectory H20, step 5 (B89 moves to position 6, R51 moves to front) does not align with the established K3 split rules. This case remains **untested** and requires further validation.

**Applicability:**  
These rules apply when the color cards of the pressed key are split (one in left, one in right) or both in the left half. Use them to rearrange the queue toward the goal state.
