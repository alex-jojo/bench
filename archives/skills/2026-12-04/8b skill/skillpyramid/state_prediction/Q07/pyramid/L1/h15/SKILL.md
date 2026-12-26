---
name: state-prediction-q07-h15
description: |
  Applies color-specific rearrangement rules using shared case handling
---

### Color-Specific Rearrangement Application

**Purpose**  
Execute color-based card transformations using shared case determination logic.

**When to Use**  
- When applying color-specific rearrangement rules for keys K1 (Blue), K2 (Red), or K3 (Green).  
- After determining the positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT) via shared logic.

**Inputs / Expected Context**  
- Current queue state (six distinct card IDs).  
- Target color (B, R, or G) mapped to key (K1, K2, K3).  
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.

**Workflow**  
1. [reuse skill: color-position-case-handling | when: determine case | provides: position classification]  
2. Apply color-specific transformation rules:  
   - **K1 (Blue)**:  
     - BOTH_LEFT → Move to right half (positions 4–6).  
     - SPLIT → Move both to right half.  
   - **K2 (Red)**:  
     - BOTH_LEFT → Move to right half.  
     - BOTH_RIGHT → Move to left half.  
     - SPLIT → Move to right half.  
   - **K3 (Green)**:  
     - BOTH_LEFT → Move to front (positions 1–2).  
     - SPLIT → Move both to right half (unresolved case; use with caution).  

**Verification**  
- Confirm transformation aligns with expected positional rules.  
- Validate queue state matches documented examples (e.g., K1 BOTH_LEFT → right half).

**Constraints / Guardrails**  
- Avoid use for untested cases (e.g., K3 SPLIT) without additional validation.  
- Assumes consistent case determination via shared logic.

**Output**  
- Updated queue state with applied color-specific rearrangement.
