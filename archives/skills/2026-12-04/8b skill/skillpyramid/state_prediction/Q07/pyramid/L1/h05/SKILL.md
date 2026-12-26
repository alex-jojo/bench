---
name: state-prediction-q07-h05
description: |
  Applies color-position transformations using pre-defined rules after determining card position cases via the shared skill
---

### State Prediction Q07 H05

**Purpose**  
Execute color-position transformations using pre-defined rules after determining card position cases via the shared skill.

**When to Use**  
- After confirming the position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) for the target color.  
- When applying color-specific rearrangement rules for K1 (B), K2 (R), or K3 (G).

**Inputs / Expected Context**  
- Current queue state (six distinct card IDs).  
- Target color (B, R, or G) mapped to K1, K2, or K3.  

**Workflow**  
1. **Determine Case**:  
   [reuse skill: color-position-case-handling | when: determining card position cases | provides: case-based transformation logic]  
2. **Apply Rules Based on Case**:  
   - **K1 (B) - SPLIT**: Swap left B card to end, right B card to left.  
   - **K2 (R) - BOTH_RIGHT**: Move both R cards to left half (positions 3 and 4).  
   - **K2 (R) - SPLIT**: Move left R card to right half, right R card to left half.  
   - **K3 (G) - BOTH_LEFT**: Move both G cards to front (positions 1 and 2).  

**Verification**  
- Confirm the queue state matches expected transformations after each key press.  
- Validate that case classification aligns with the shared skill's output.

**Constraints / Guardrails**  
- Relies on color-position-case-handling for accurate case classification.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.

**Output**  
- Updated queue state after applying the transformation based on the color and case.
