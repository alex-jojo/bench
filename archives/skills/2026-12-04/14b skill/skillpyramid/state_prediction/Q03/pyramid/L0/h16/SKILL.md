---
name: state-prediction-q03-h16
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Supported Rules:**
- **K2 (R) with SPLIT**: When the two red cards are in positions 1–3 and 4–6 (split), pressing K2 rotates the first three cards right by one position.  
  - *Evidence*: In H16, steps 1 and 2 show this pattern:  
    - Step 1: `["R76","B43","B5"]` → `["B5","R76","B43"]` (rotation right).  
    - Step 2: `["B5","R76","B43"]` → `["B43","B5","R76"]` (rotation right).  

- **K1 (G) with BOTH_RIGHT**: When the two green cards are in positions 4–6 (BOTH_RIGHT), pressing K1 moves them to positions 4–5 and shifts the last card of the right half (position 6) to the end.  
  - *Evidence*: In H16, step 3:  
    - Before: `["B43","B5","R76","R33","G97","G22"]` (G cards at 5–6).  
    - After: `["B43","R76","R33","G97","G22","B5"]` (G cards at 4–5; B5 moved to 6).  

**Unresolved Cases:**
- **K1 (G) with BOTH_LEFT**: Not observed in this trajectory.  
- **K1 (G) with SPLIT**: Not observed.  
- **K3 (B) with BOTH_LEFT or BOTH_RIGHT**: Only observed with SPLIT (H16, step 4 and 6), but effects remain ambiguous.  

**Applicability:**  
- Use K2 to rotate the first three cards right when red cards are split.  
- Use K1 to move green cards left when both are in the right half.  
- Avoid assuming rules for untested cases (e.g., K3 with BOTH_LEFT).  

**Cited Trajectory:** H16 (steps 1–6).
