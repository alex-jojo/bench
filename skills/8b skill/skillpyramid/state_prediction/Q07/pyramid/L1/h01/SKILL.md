---
name: state-prediction-q07-h01
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with shared card movement
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 with Shared Card Movement

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT (both B cards in positions 1–3):** Move the two B cards to positions 2 and 4.  
    *Example:* Trajectory H01, step 1: B cards at 1 and 3 → after K1, B cards at 2 and 4.  
  - **SPLIT (one B in 1–3, one in 4–6):** [reuse skill: card-halves-rearrangement | when: split case for B | provides: half-based movement]  
    *Example:* Trajectory H01, step 4: B at 3 (first half) → moved to 4.  
  - **BOTH_RIGHT (both B cards in 4–6):** No change (observed in step 5, where B cards at 5 and 6 remain unchanged).  

- **K2 (R):**  
  - **BOTH_RIGHT (both R cards in 4–6):** Move both R cards left by one position.  
    *Example:* Trajectory H01, step 3: R cards at 5 and 6 → moved to 4 and 5.  
  - **BOTH_LEFT (both R cards in 1–3):** No change.  
    *Example:* Trajectory H01, step 6: R cards at 2 and 3 remain unchanged.  
  - **SPLIT (one R in 1–3, one in 4–6):** [reuse skill: card-halves-rearrangement | when: split case for R | provides: half-based movement]  

- **K3 (G):**  
  - **SPLIT (one G in 1–3, one in 4–6):** [reuse skill: card-halves-rearrangement | when: split case for G | provides: half-based movement]  
    *Example:* Trajectory H01, step 2: G at 6 → moved to 3.  
  - **BOTH_RIGHT (both G cards in 4–6):** No change.  
  - **BOTH_LEFT (both G cards in 1–3):** [reuse skill: card-halves-rearrangement | when: split case for G | provides: half-based movement]  

**Unresolved Cases:**  
- **K1 BOTH_RIGHT:** Step 5 shows no change, but this could be an exception or a rule requiring further data.  
- **K2 SPLIT:** No observed examples to determine behavior.  
- **K3 BOTH_LEFT:** No observed examples to determine behavior.  

**Observations:**  
- The rules are derived from direct comparisons of before/after queues in the trajectory.  
- Some rules (e.g., K1 BOTH_RIGHT) are inferred from lack of change, but may not apply universally.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the derived rules.  

**Caveats:**  
- A single example cannot establish universal rules.  
- Alternative explanations (e.g., K1 BOTH_RIGHT being a no-op) are possible but not ruled out.
