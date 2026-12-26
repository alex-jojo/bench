---
name: state-prediction-q11-h10
description: |
  Skill: Key Press Rearrangement Rules for Instance Q11
---

### Skill: Key Press Rearrangement Rules for Instance Q11

**Supported Rules:**

1. **K1 (Red Inspection):**  
   - **BOTH_LEFT** (both red cards in positions 1–3): Rotates positions 4–6 **left once**.  
     - *Evidence:* Steps 2 and 3 show `B54, B90, G85` → `B90, G85, B54` → `G85, B54, B90`.  

2. **K3 (Blue Inspection):**  
   - **SPLIT** (one blue card in positions 1–3, one in 4–6): Swaps blue cards between positions 3 and 6, and shifts other cards left.  
     - *Evidence:* Steps 5 and 6 show `B90 (pos2), B54 (pos4)` → `B54 (pos3), B90 (pos6)` and `B54 (pos3), B90 (pos6)` → `B90 (pos5), B54 (pos6)`.  

**Unresolved Cases:**  
- **K2 (Green Inspection):** No clear pattern from the single SPLIT case (step 1). The green cards (positions 1 and 4) moved G85 to position 6, but the B cards (positions 4–5) swapped. Further data needed to confirm if this is a specific swap or part of a broader rule.  

**Applicability:**  
- Use K1’s rotation for BOTH_LEFT red pairs.  
- Use K3’s SPLIT swap for blue cards split across halves.  
- Avoid assuming K2 rules without additional evidence.  

**Trajectory Cited:** H10 (steps 1–6).
