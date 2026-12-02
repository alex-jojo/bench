

```markdown
# Skill: Key Press Effects Based on Card Positioning for Instance Q09

## Application Procedure
1. **Identify the color** of the pressed key (K1: Red, K2: Blue, K3: Green).
2. **Determine the position case** of the two cards of that color:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card in positions 1–3, one in positions 4–6.
3. **Apply the corresponding rule** based on the key and position case.

## Conditional Rules

### K1 (Red)
- **BOTH_LEFT**:
  - Move the **rightmost Red card to position 6** (end of queue).  
    *Example:* Positions [R1 (1), R2 (2), R3 (3)] → [R1 (1), R2 (2), R3 (6)].
  - *Evidence:* H02, H08, H12, H15.
- **BOTH_RIGHT**:
  - Move both Red cards to **split positions** (one in left, one in right).  
    *Example:* Positions [R4 (4), R5 (5)] → [R4 (3), R5 (5)].  
  - *Evidence:* H01, H03, H09, H10, H14.
- **SPLIT**:
  - Move the **left Red card to the right half**.  
    *Example:* Positions [R1 (1), R6 (6)] → [R1 (2), R6 (6)].  
    *Note:* Conflicting evidence in H07 and H17 suggests uncertainty.  
  - *Evidence:* H01, H04, H07, H10, H11, H17, H18.

### K2 (Blue)
- **BOTH_LEFT**:
  - Move the **rightmost Blue card to position 6**.  
    *Example:* Positions [B1 (1), B2 (2), B3 (3)] → [B1 (1), B2 (2), B3 (6)].  
  - *Evidence:* H02, H04, H08, H15, H17.
- **BOTH_RIGHT**:
  - **No change** (observed in H03, H04, H08, H10, H12, H13, H15, H17).  
  - *Alternative:* Reverse the left half (positions 1–3) as seen in H20.  
  - *Evidence:* H03, H04, H08, H10, H12, H13, H15, H17, H20.
- **SPLIT**:
  - Move the **left Blue card to the right half**.  
    *Example:* Positions [B1 (1), B6 (6)] → [B1 (5), B6 (6)].  
  - *Evidence:* H02, H04, H07, H10, H11, H17, H18.

### K3 (Green)
- **BOTH_LEFT**:
  - Move both Green cards to the **right half** (positions 4–6).  
    *Example:* Positions [G1 (1), G2 (2), G3 (3)] → [G1 (4), G2 (5), G3 (6)].  
  - *Evidence:* H02, H03, H09, H12, H15, H19.
- **BOTH_RIGHT**:
  - Move the **left Green card to the left half**.  
    *Example:* Positions [G4 (4), G5 (5), G6 (6)] → [G4 (1), G5 (5), G6 (6)].  
  - *Evidence:* H03, H12, H14, H17, H19, H20.
- **SPLIT**:
  - Move the **right Green card to the left half**.  
    *Example:* Positions [G1 (1), G6 (6)] → [G1 (1), G6 (3)].  
    *Note:* Conflicting evidence in H15 and H20 suggests uncertainty.  
  - *Evidence:* H02, H04, H07, H09, H10, H11, H14, H17, H18, H20.

## Unresolved Cases
- **K1 (Red) in SPLIT**: Conflicting rules suggest moving the left card to the right half (H07, H17) or swapping with other cards (H19).  
- **K2 (Blue) in BOTH_RIGHT**: Observed no change in most cases, but H20 shows left half reversal.  
- **K3 (Green) in SPLIT**: Conflicting rules suggest moving the left card to the left end (H15) or the right card to the left half (H20).  

## Notes
- Rules are based on observed trajectories (H01–H20) and may not generalize to all states.  
- Actions with no visible effect (e.g., K3 in SPLIT in H06) may be context-dependent or irrelevant.  
- Always verify the position case before applying a rule to avoid unintended outcomes.
```