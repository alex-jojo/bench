---
name: state-prediction-tk11-h04
description: |
  Skill Output
---

```markdown
### Skill Output

**Supported Rules:**
- **V3 (C, D):**  
  - **EQUAL** (C == D): Δ = [0, 0, +1, -1]  
  - **LOW** (C < D): Δ = [0, 0, 0, +1]  
- **V1 (A, B):**  
  - **LOW** (A < B): Δ = [ +1, -1, 0, +1 ]  
- **V2 (B, C):**  
  - **LOW** (B < C): Δ = [ 0, -1, 0, +1 ]  

**Applicability:**  
- Rules are derived from trajectory steps where valves opened and their effects on tanks.  
- **V3** rules are confirmed by two steps (EQUAL and LOW).  
- **V1** and **V2** rules are inferred from their respective steps, though **V1**'s delta for D (+1) and **V2**'s delta for D (+1) contradict the problem's setup (only connected tanks should change).  

**Unresolved Cases:**  
- **V1** and **V2** deltas affecting non-connected tanks (e.g., D) are inconsistent with the problem's description. These may be data errors or unaccounted rules.  
- **V3**'s LOW case (Δ = [0, 0, 0, +1]) is supported by one step but may require validation.  

**Trajectory Evidence:**  
- **H04**: Steps 1, 2, 3, 4, 5, 6, 7, 8 confirm deltas for all valves.  
- **Unverified**: Steps involving V1 and V2 show D changes, which may indicate a flaw in the problem's assumptions or data.  

**Future Tasks:**  
- Validate **V1** and **V2** deltas for non-connected tanks.  
- Confirm **V3**'s LOW case with additional steps.  
```
