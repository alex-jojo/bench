---
name: state-prediction-q02-h20
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

1. **K1 (B) - BOTH_RIGHT**  
   When both blue cards are in positions 4–6, pressing K1 moves them left by one position (e.g., from positions 5–6 to 4–5). The card originally in position 3 shifts to position 6.  
   - *Evidence*: Trajectory H20, steps 2 and 3.  

2. **K2 (G) - BOTH_LEFT**  
   When both green cards are in positions 1–3, pressing K2 moves them to the front (positions 1–2). The rest of the queue shifts right, with the card originally in position 2 moving to position 6.  
   - *Evidence*: Trajectory H20, step 1.  

**Unresolved Cases:**  
- **K3 (R)**: No consistent rule is established from the trajectory. The only observed action (step 4) involved swapping position 1 (G81) with position 4 (B33) when both R cards were in the right half, but this may be coincidental or require further data.  
- **K1 (B) - SPLIT** and **K2 (G) - SPLIT**: No observed actions in the trajectory for these branches.  
- **K3 (R) - BOTH_LEFT/SPLIT**: No observed actions for these branches.  

**Applicability:**  
Use the above rules for their respective conditions. Avoid assumptions about K3 until more evidence is available.  

**Trajectory Cited:** H20.
