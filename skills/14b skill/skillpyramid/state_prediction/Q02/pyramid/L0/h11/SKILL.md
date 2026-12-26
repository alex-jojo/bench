---
name: state-prediction-q02-h11
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
1. **K3 (Red inspection) - BOTH_LEFT**:  
   When both red cards are in positions 1–3 (BOTH_LEFT), rotate the first three positions **right by one**.  
   - Example: In trajectory H11, pressing K3 on `[R17, R88, B38, ...]` → `[B38, R17, R88, ...]`.  
   - Confirmed by steps 2 and 3 of H11.

2. **K1 (Blue inspection) - BOTH_RIGHT**:  
   When both blue cards are in positions 4–6 (BOTH_RIGHT), **swap positions 3 ↔ 4** and **positions 5 ↔ 6**.  
   - Example: In H11, pressing K1 on `[..., G26, B38, G76, B10]` → `[..., B38, G76, B10, G26]`.  
   - Confirmed by step 1 of H11.

**Unresolved Cases:**  
- **K2 (Green inspection)**: Only one instance observed (step 4 of H11) where both green cards were in the right half (BOTH_RIGHT). The action moved `B10` (position 5) to the front, but the exact rearrangement rule is **untested** due to insufficient data. The observed effect may not generalize without further examples.

**Terminal Outcome:**  
The trajectory failed to reach the goal within the budget (reward = 0), but intermediate steps confirm the rules for K1 and K3. K2’s behavior remains uncertain.  

**Cited Trajectory:**  
- H11: Steps 1 (K1), 2–3 (K3), and 4 (K2).
