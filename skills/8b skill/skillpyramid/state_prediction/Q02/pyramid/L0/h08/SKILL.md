---
name: state-prediction-q02-h08
description: |
  Skill Output
---

### Skill Output

**Skill: K1 in Split Case Moves Left B Card to Position 1**

**Rules Supported:**
- **K1 (Blue)**: When the two blue cards are in a **split** (one in positions 1–3, one in 4–6), pressing K1 moves the **leftmost blue card** to **position 1**. The rightmost blue card remains in its original half (e.g., position 4–6).  
  - *Example:* In step 3, the blue cards were at positions 3 and 4 (split). Pressing K1 moved the left blue card (position 3) to position 1, while the right blue card (position 4) stayed in the right half.

**Applicability:**
- This rule applies only to **split** cases for K1. Other cases (BOTH_LEFT, BOTH_RIGHT) are **untested** in this trajectory.

**Unresolved Cases:**
- **K1 in BOTH_LEFT or BOTH_RIGHT**: No observations in the trajectory.  
- **K2 (Green) and K3 (Red)**: Rules for split/BOTH cases are **not established** due to limited evidence.  
- **K2 in BOTH_LEFT or BOTH_RIGHT**: No observations in the trajectory.  
- **K3 in BOTH_LEFT or SPLIT**: No observations in the trajectory.

**Evidence Cited:**
- Trajectory H08: Steps 3 and 4 demonstrate K1's behavior in split cases.  
- Other steps (e.g., K2, K3) show no consistent patterns, leaving their rules **untested**.  

**Note:** This skill is provisional and applies only to the observed cases. Unresolved cases may require further exploration.
