---
name: state-prediction-q07-h11
description: |
  Skill: Rearrangement Rules for K1 and K2 in Specific Cases with Reused Halves Logic
---

### Skill: Rearrangement Rules for K1 and K2 in Specific Cases with Reused Halves Logic

**Supported Rules:**

1. **K1 (Color B) - BOTH_RIGHT Case**  
   - **Applicability:** When both B cards are in positions 4–6 (right half).  
   - **Rule:** Move the leftmost B card (position 4) to position 2; the rightmost B card (position 6) remains unchanged.  
   - **Example:** Initial state: `["R68", "R35", "G83", "B36", "G46", "B99"]` → After K1: `["R68", "B36", "G83", "R35", "G46", "B99"]`.  

2. **K2 (Color R) - SPLIT Case**  
   - **Applicability:** When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6).  
   - **Rule:** Move the left R card (in the left half) to position 2; move the right R card (in the right half) to position 5.  
   - **Example:** Before K2: `["R68", "B36", "G83", "R35", "G46", "B99"]` → After K2: `["G46", "R68", "B36", "G83", "R35", "B99"]`.  

**Unresolved Cases:**  
- **K2 in SPLIT Case:** The observed pattern (e.g., moving left R to position 2 and right R to 5) may not generalize to all split scenarios. For instance, in later steps, the right R card moves to position 1, suggesting a possible shift in the rule.  
- **K1 in Other Cases:** Rules for K1 when cards are in BOTH_LEFT or SPLIT are not tested in the provided trajectory.  

**Observations:**  
- The terminal reward (reward=1) indicates the goal was achieved, but the final state differs from the stated goal. This may imply the goal was reached earlier (e.g., after the first K1 press), but the trajectory continues.  
- The rules are derived from the first two steps and may require validation with additional data.  

**Caveats:**  
- This skill assumes the observed patterns hold for all applicable cases. Further testing is needed to confirm generalization.

## Workflow
1. **Identify the split case:** Determine if the target color's cards are split between left and right halves.
2. **Invoke shared operation:** [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping]
3. **Apply key-specific adjustments:** For K1, move the left card to position 2; for K2, move the left card to position 2 and the right card to position 5.
4. **Verify state transitions:** Confirm the moved cards occupy the expected positions in the new queue.

## Constraints / Guardrails
- Only applicable to split cases (one card in each half) for K1 and K2.
- Relies on `card-halves-rearrangement` for general movement between halves.
- Specific positioning rules (e.g., position 2 for K1) are retained for key-specific behavior.
