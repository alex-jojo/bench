---
name: state-prediction-q07-h01
description: |
  Applies color-specific rearrangement rules based on position cases determined by color-position-case-handling
---

## Color-Specific Rearrangement Rules

### Purpose
Executes transformation rules for keys K1 (Blue), K2 (Red), and K3 (Green) based on position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the color-position-case-handling skill.

### When to Use
- After determining card position cases via color-position-case-handling.
- When applying color-specific transformation rules for key presses.

### Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Target color (B, R, or G) corresponding to the key (K1, K2, K3).
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.

### Workflow
1. **Determine Position Case**  
   [reuse skill: color-position-case-handling | when: position case analysis | provides: case classification]  
   Use the color-position-case-handling skill to classify the target color's cards into BOTH_LEFT, BOTH_RIGHT, or SPLIT.

2. **Apply Color-Specific Rules**  
   - **K1 (Blue)**:  
     - BOTH_LEFT → Move cards to SPLIT (one in left, one in right).  
     - SPLIT → Move cards to BOTH_RIGHT.  
     - BOTH_RIGHT → No change (untested).  
   - **K2 (Red)**:  
     - BOTH_RIGHT → Move left card to LEFT_HALF (e.g., position 5 → 4).  
     - BOTH_LEFT → No change (untested).  
   - **K3 (Green)**:  
     - SPLIT → Move right card to LEFT_HALF (e.g., position 6 → 3).  
     - BOTH_RIGHT → No change (untested).  

### Verification
- Confirm the position case classification matches the observed card positions.  
- Validate the transformation aligns with the expected rules for the color and case.  

### Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  

### Output
- Updated queue state after applying the transformation based on the color and case.
