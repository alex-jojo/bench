---
name: state-prediction-q07-h14
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3 with shared card movement logic
---

### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**

- **K2 (R):**
  - **BOTH_LEFT:** Swap positions 1 and 5.  
    *Example:* In trajectory H14, pressing K2 on the initial queue (BOTH_LEFT) swapped G16 (pos 1) and B80 (pos 5), resulting in [B80, R1, R73, G12, G16, B91].

- **K3 (G):**
  - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case | provides: half-based card movement]
  - **BOTH_RIGHT:** Swap positions 4 and 5.  
    *Example:* In step 4, pressing K3 on [B80, R1, R73, G16, B91, G12] swapped G16 (pos 4) and B91 (pos 5), resulting in [B80, R1, R73, B91, G12, G16].

- **K1 (B):**
  - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case | provides: half-based card movement]
  - **BOTH_LEFT:** No observed effect in trajectory H14 (step 5).  
    *Note:* The queue remained unchanged, suggesting either no action or an untested rule.

**Unresolved Cases:**
- **K1 (B) in BOTH_LEFT:** The observed step (step 5) showed no change, but this could be due to the specific queue state or an untested rule.
- **K1 (B) in BOTH_RIGHT:** No evidence in the provided trajectory.
- **K3 (G) in BOTH_LEFT:** No evidence in the provided trajectory.

**Observations:**
- The rules apply consistently to the observed cases but may not cover all possible scenarios. For example, K1's BOTH_LEFT case remains untested. The terminal reward of 0 indicates the goal state was not achieved within the budget, but individual steps (e.g., K3's BOTH_RIGHT swap) were correctly applied.
