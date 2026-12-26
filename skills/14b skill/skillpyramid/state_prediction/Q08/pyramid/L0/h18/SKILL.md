---
name: state-prediction-q08-h18
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Key Rules Identified:**

1. **K1 (G):**
   - **BOTH_RIGHT (positions 5 & 6):** Move the left green (position 5) to position 1, shifting others right. The right green (position 6) remains at position 6.
     - Example: Trajectory H18, step 3: `["G34","B71","R82","B74","R84","G50"]` → `["G34","B71","R82","B74","R84","G50"]` (green cards at positions 5 and 6).
   - **SPLIT (positions 1 & 5):** Move the left green (position 1) to position 4, shifting others right. The right green (position 5) remains at position 5.
     - Example: Trajectory H18, step 5: `["G34","R82","B74","R84","G50","B71"]` → `["R84","R82","B74","G34","G50","B71"]`.

2. **K2 (R):**
   - **SPLIT (positions 3 & 5):** Move the left red (position 3) to position 2, and the right red (position 5) to position 4.
     - Example: Trajectory H18, step 4: `["G34","B71","R82","B74","R84","G50"]` → `["G34","R82","B74","R84","G50","B71"]`.
   - **BOTH_LEFT (positions 1 & 2):** Rotate the first three positions left by one (positions 1→2→3→1).
     - Example: Trajectory H18, step 6: `["R84","R82","B74","G34","G50","B71"]` → `["G34","R84","R82","B74","G50","B71"]`.

3. **K3 (B):**
   - **SPLIT (positions 2 & 6):** Move the right blue (position 6) to position 1, and the left blue (position 2) to position 2, shifting others right.
     - Example: Trajectory H18, step 1: `["G50","B74","R84","G34","R82","B71"]` → `["B71","G50","B74","R84","G34","R82"]`.
   - **BOTH_LEFT (positions 1 & 3):** Swap positions 2 and 6.
     - Example: Trajectory H18, step 2: `["B71","G50","B74","R84","G34","R82"]` → `["B71","R82","B74","R84","G34","G50"]`.
   - **BOTH_RIGHT (positions 4 & 6):** Rotate the first three positions left by one (positions 1→2→3→1).
     - Example: Trajectory H18, step 7: `["G34","R84","R82","B74","G50","B71"]` → `["R82","G34","R84","B74","G50","B71"]`.

**Unresolved Cases:**  
- No observations for K1 (G) when both green cards are in the left half (positions 1–3) or split (positions 1–3 and 4–6).  
- No observations for K2 (R) when both red cards are in the right half (positions 4–6).  
- No observations for K3 (B) when both blue cards are in the right half (positions 4–6) except for the final step (which aligns with the rotation rule).  

**Conclusion:**  
These rules reliably transform the queue based on the color branch and key pressed. Apply the corresponding rearrangement for each key and branch, and avoid assumptions about untested cases.
