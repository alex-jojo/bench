---
name: state-prediction-q07-h07
description: |
  Applies split-specific card movement rules for K1 (B) and K2 (R) using color-position-case-handling to classify position cases.
---

### Skill: Split-Case Card Movement (K1/B, K2/R)
**Purpose**  
Execute color-specific card movements for split configurations (one card in left half, one in right half) for K1 (Blue) and K2 (Red) using pre-classified position cases.

**When to Use**  
- After determining the position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) via `color-position-case-handling`.  
- Only when the color's cards are in a **split** configuration (one in left half, one in right half).  

**Inputs / Expected Context**  
- Current queue state (six distinct card IDs).  
- Target color (B for K1, R for K2).  
- Pre-determined position case (via `color-position-case-handling`).  

**Workflow**  
1. [reuse skill: color-position-case-handling | when: split | provides: case classification]  
2. **For K1 (B) split**: Move the **right B card** to the left half (positions 1–3).  
3. **For K2 (R) split**: Move the **left R card** to the right half (positions 4–6).  

**Verification**  
- Confirm the moved card's new position aligns with the specified half.  
- Ensure no unintended changes to non-target cards.  

**Constraints / Guardrails**  
- Only applies to **split** cases; ignores BOTH_LEFT/BOTH_RIGHT.  
- Relies on `color-position-case-handling` for case classification.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  

**Output**  
- Updated queue state with target card moved to the specified half.
