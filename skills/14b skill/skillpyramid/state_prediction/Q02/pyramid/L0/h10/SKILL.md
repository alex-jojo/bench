---
name: state-prediction-q02-h10
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

1. **K3 (R) - BOTH_RIGHT:**  
   When both R cards are in positions 4–6 (right half), pressing **K3** swaps the first R (position 4) with the first card in the left half (position 1).  
   - **Evidence:** Trajectory H10, step 1: R cards at positions 4 and 6 → swapped R98 (position 4) with B13 (position 1).

2. **K1 (B) - SPLIT:**  
   When B cards are split (one in left half, one in right half), pressing **K1** swaps the first card in the left half (position 1) with the first card in the right half (position 4).  
   - **Evidence:** Trajectory H10, step 2: B cards at positions 3 and 4 (split) → swapped R98 (position 1) with B13 (position 4).  
   - **Unresolved Case:** Step 3 shows inconsistent results (B cards at positions 1 and 4, but swapping positions 1 and 4 did not fully align with observed outcomes).

**Unresolved Cases:**  
- The exact rule for **K1 (B)** when B cards are in positions 1 and 4 (split) remains ambiguous. Step 3’s outcome suggests a more complex rearrangement than a simple swap between positions 1 and 4.  
- No evidence for **K2 (G)** behavior in this trajectory.

**Applicability:**  
- Use the above rules for **K1** and **K3** when their respective color pairs are in the specified configurations.  
- Avoid assuming **K2** has any effect without further evidence.  

**Cited Trajectory:** H10 (steps 1–4).
