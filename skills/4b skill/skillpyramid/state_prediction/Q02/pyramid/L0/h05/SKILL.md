---
name: state-prediction-q02-h05
description: |
  Supported Rules:
---

The skill identifies the rearrangement rules for keys K1, K2, and K3 based on the provided trajectories. Here's the analysis:

### Supported Rules:
1. **K1 (B):**
   - **BOTH_LEFT:** When both B cards are in the left half (positions 1–3), they are **swapped** to the left half.  
     - Example: Step 2 (before: `R66`, `R29`, `B82`, ...) → after: `R29`, `G93`, `R66`, ... (B82 and R66 swapped in left half).
   - **SPLIT:** When one B card is in the left half and one in the right, the **left B card is moved to the right half**, while the right B card remains.  
     - Example: Step 1 (before: `B82` at 3, `B42` at 6) → after: `B82` at 4, `B42` at 6.  
     - Example: Step 4 (before: `B42` at 3, `B82` at 4) → after: `B82` at 1, `B42` at 4.

2. **K2 (G):**
   - **SPLIT:** When G cards are split (one in each half), **no change** occurs.  
     - Example: Step 3 (before: `G93` at 2, `G35` at 5) → after: same positions.

3. **K3 (R):**
   - **BOTH_LEFT:** When both R cards are in the left half, they are **swapped**.  
     - Example: Step 2 (before: `R66` at 2, `R29` at 3) → after: `R29` at 1, `R66` at 3.  
   - **SPLIT:** When R cards are split (one in each half), **no change** occurs.  
     - Example: Step 5 (before: `R29` at 2, `R66` at 5) → after: same positions.

### Unresolved Cases:
- **K1 (B):** The rule for SPLIT is inconsistent in the fourth step (left B card moved to left half) vs. first step (left B card moved to right half). This may indicate an error in the trajectory or an untested possibility that the rule depends on the key's color or other factors not captured in the data.

### Evidence:
- **Trajectory H05:** The rules apply consistently for K3 (BOTH_LEFT → swap, SPLIT → no change) and K2 (SPLIT → no change). K1’s SPLIT rule shows conflicting behavior, but the majority of cases (e.g., step 1) support the "left B card moved to right half" rule.

### Conclusion:
The rules are applied as described above, with K1’s SPLIT rule requiring further validation due to inconsistent behavior in the provided data.
