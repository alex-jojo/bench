---
name: state-prediction-q07-h12
description: |
  Applies color-specific card rearrangement rules based on position cases for keys K1, K2, K3 using shared classification
---

### State Prediction Q07-H12: Color-Specific Card Rearrangement

**Purpose**  
Execute color-based card transformations using position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for keys K1 (Blue), K2 (Red), and K3 (Green) via shared classification.

**When to Use**  
- When applying observed rearrangement patterns from trajectory H12.  
- For color-position transformations with confirmed rules (K1, K2) but ambiguous behavior (K3).

**Inputs / Expected Context**  
- Current queue state (six distinct card IDs).  
- Target color (B, R, or G) mapped to keys via inspection_colors.  
- Reuse of `color-position-case-handling` to determine position cases.

**Workflow**  
1. **Trigger Case Analysis**:  
   [reuse skill: color-position-case-handling | when: color-position analysis | provides: case classification]  
   Use this skill to identify card positions for the target color.  

2. **Apply Color-Specific Rules**:  
   - **K1 (Blue)**:  
     - BOTH_LEFT → SPLIT (observed in H12: positions 1/3 → 2/4).  
   - **K2 (Red)**:  
     - BOTH_LEFT → SPLIT (observed in H12: positions 1/3 → 3/5).  
     - SPLIT → SPLIT (untested pattern: positions 3/5 → 1/4).  
   - **K3 (Green)**:  
     - BOTH_RIGHT → BOTH_RIGHT (ambiguous: positions 5/6 → 4/5).  

3. **Modify Queue State**:  
   Execute transformations based on the determined case and color rules.

**Verification**  
- Confirm position case classification matches observed patterns.  
- Validate transformations align with H12's confirmed rules for K1 and K2.  

**Constraints / Guardrails**  
- Only applies to tested cases (K1, K2 BOTH_LEFT/SPLIT).  
- K3’s BOTH_RIGHT behavior remains ambiguous and untested.  

**Output**  
- Updated queue state after applying color-specific position transformations.
