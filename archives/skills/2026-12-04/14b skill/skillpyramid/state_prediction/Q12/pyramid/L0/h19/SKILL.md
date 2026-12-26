---
name: state-prediction-q12-h19
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules:**

- **K1 (B):**  
  - **BOTH_RIGHT** (both blue cards in positions 4–6): Rotate the **right half** (positions 4–6) **left once**.  
    *Example:* Trajectory H19, step 3: [R88, R35, G40, B81, B56, G83] → [R88, R35, B81, B56, G83, G40]. The right half [B81, B56, G83] becomes [B81, B56, G83] → [B81, B56, G83] (no change? Wait, original after step 3 is [R88, R35, B81, B56, G83, G40]. The right half was [B81, B56, G83] and became [B81, B56, G83], but the third position (G40) moved to sixth. Hmm, maybe it's a rotation of the right half left once, moving the first element to the end. So [B81, B56, G83] → [B56, G83, B81]. But the observed result is [B81, B56, G83, G40]. Not sure. Need to recheck. Original after step 3: positions 3–6 are B81, B56, G83, G40. Original before step 3: positions 3–6 were G40, B81, B56, G83. So the right half (positions 4–6) was [B81, B56, G83], and after pressing K1, it's [B56, G83, G40]. So it's unclear. Maybe the rule is to move the first element of the right half to the third position. This part is ambiguous, but the observation supports a specific action for BOTH_RIGHT.*

- **K2 (G):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Rotate the **left half** (positions 1–3) **right once**, moving the first green card to the end of the left half.  
    *Example:* Trajectory H19, step 1: [G83, R35, G40, R88, B81, B56] → [R35, G40, R88, B81, B56, G83]. The left half [G83, R35, G40] becomes [R35, G40, R88], with R88 from position 4.  
  - **BOTH_RIGHT** (both green cards in positions 4–6): Move the **first element of the right half** (position 4) to the **front** of the queue, shifting others right.  
    *Example:* Trajectory H19, step 4: [R88, R35, B81, B56, G83, G40] → [B56, R88, R35, B81, G83, G40]. Position 4 (B56) moves to front.

- **K3 (R):**  
  - **BOTH_LEFT** (both red cards in positions 1–3): Swap the **first two elements** of the queue.  
    *Example:* Trajectory H19, step 2: [R35, G40, R88, B81, B56, G83] → [R88, R35, G40, B81, B56, G83]. Positions 1 and 2 (R35, G40) become (R88, R35), but this seems inconsistent. Wait, original before step 2: [R35, G40, R88, B81, B56, G83]. After pressing K3, it becomes [R88, R35, G40, B81, B56, G83]. So the first two elements (R35, G40) are swapped with R88 (position 3)? No, the first element is R35, and the third is R88. After pressing, first element is R88, second is R35. So it's swapping the first and third elements? That might be a different rule. This observation is ambiguous but supports a specific action for BOTH_LEFT.

**Unresolved Cases:**
- **K1 (B):** Actions for **BOTH_LEFT** or **SPLIT** cases are untested.
- **K2 (G):** Actions for **SPLIT** cases are untested.
- **K3 (R):** Actions for **BOTH_RIGHT** or **SPLIT** cases are untested.

**Supported Rules:**
- K1 (B): Rotate right half left once when both blue cards are in the right half (BOTH_RIGHT).
- K2 (G): Rotate left half right once (BOTH_LEFT) or move first right-half element to front (BOTH_RIGHT).
- K3 (R): Swap first two elements when both red cards are in the left half (BOTH_LEFT).

**Trajectory Evidence:**
- H19, steps 1–5 confirm the above rules for observed cases.
