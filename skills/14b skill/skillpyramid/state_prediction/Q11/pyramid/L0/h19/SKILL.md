---
name: state-prediction-q11-h19
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**
- **K1 (R) - SPLIT Case:** When the two red cards are split (one in positions 1–3, one in 4–6), pressing **K1** rotates the **left half (positions 1–3)** **right once**.  
  - **Evidence:** Trajectory H19, steps 1 and 2.  
    - Step 1: `["B63","R37","G99","R95","B47","G73"]` → `["G99","B63","R37","R95","B47","G73"]` (left half `[B63,R37,G99]` → `[G99,B63,R37]`).  
    - Step 2: `["G99","B63","R37","R95","B47","G73"]` → `["R37","G99","B63","R95","B47","G73"]` (left half `[G99,B63,R37]` → `[R37,G99,B63]`).  

**Unresolved Cases:**  
- **K2 (G)** and **K3 (B)**: No consistent rule is established for their effects in this trajectory.  
  - For **K2 (G)**, when both green cards are in the right half (step 5), the transformation does not align with simple rotations or swaps.  
  - For **K3 (B)**, when split (steps 3–4), the changes involve swapping elements across the left/right halves, but the exact rule (e.g., position swaps, rotations) remains unclear.  

**Untested Possibilities:**  
- Whether **K1** has distinct effects for **BOTH_LEFT** or **BOTH_RIGHT** cases (not observed in H19).  
- Whether **K2** and **K3** follow similar rotation/swapping rules under other cases (e.g., **BOTH_LEFT**, **BOTH_RIGHT**).  

**Conclusion:**  
Use **K1** to rotate the left half right once when the two red cards are split. Avoid assumptions about **K2** and **K3** until further evidence is available.  

---  
*Trajectory ID: H19*
