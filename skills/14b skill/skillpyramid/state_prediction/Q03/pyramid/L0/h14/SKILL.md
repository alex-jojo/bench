---
name: state-prediction-q03-h14
description: |
  Skill for Instance Q03
---

### Skill for Instance Q03

**Supported Rules:**
- **K1 (G)**: When both G cards are in the **left half** (positions 1–3), swap **positions 1 and 5**.  
  *Evidence*: Step 2 of trajectory H14: G7 (pos 1) ↔ R50 (pos 5).  

- **K2 (R)**: When both R cards are in the **right half** (positions 4–6), swap **positions 2 and 6**.  
  *Evidence*: Step 1 of H14: B35 (pos 2) ↔ G49 (pos 6).  

- **K3 (B)**: When both B cards are in the **right half** (positions 4–6), swap **positions 2 and 4**.  
  *Evidence*: Step 3 of H14: G7 (pos 2) ↔ B33 (pos 4).  

**Unresolved Cases:**
- **K3 (B)** in **SPLIT** (one B in left, one in right): No consistent rule is established.  
  *Observation*: Step 4 of H14 (B33 in pos 2, B35 in pos 6) triggers a complex rearrangement (pos 1–4 rotation), but the exact rule is **untested** and **not confirmed**.  

**Applicability:**
- Apply the above swaps **only** when the inspected color’s two cards are in the **left** or **right** half.  
- Avoid assuming rules for **SPLIT** cases (e.g., K3 with split B cards) until more data is available.  

**Caveats:**
- A single example (H14) does not confirm **always** or **never** rules.  
- The terminal reward in H14 validates that these swaps can lead to the goal, but other trajectories may reveal exceptions.  

**Trajectory Reference:**  
- H14: Steps 1–4 demonstrate the rules for K1, K2, and K3 in **BOTH_LEFT** and **BOTH_RIGHT** cases.
