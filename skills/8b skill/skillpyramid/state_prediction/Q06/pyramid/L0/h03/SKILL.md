---
name: state-prediction-q06-h03
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (G)**:
  - **BOTH_RIGHT**: Rotate the left half (positions 1-3) left by two positions.  
    *Example*: `[B27, R80, B86]` → `[B86, B27, R80]` (Step 1).
  - **SPLIT**: No observable effect (Step 3).  
    *Note*: Untested in other SPLIT scenarios.

- **K2 (B)**:
  - **BOTH_LEFT**: Shift both B cards to the right half by one position.  
    *Example*: `[G94, B86, B27]` → `[G94, B86, B27]` (Step 5).  
    *Wait*: Actual after-queue shows B cards moved to positions 3 and 4.  
    *Correction*: Move B cards to positions 3 and 4 (Step 5).  
    *Rule*: Swap B cards with adjacent cards in the right half.

- **K3 (R)**:
  - **SPLIT**: Move the left R card to the right half and the right R card to the next position.  
    *Example*: `[B86, B27, R80, R53]` → `[B86, B27, R53, R80]` (Step 2).
  - **BOTH_RIGHT**: No observable effect (Step 4).

## Unresolved Cases
- **K1 (G) SPLIT**: No effect in Step 3, but may vary in other SPLIT scenarios.  
- **K3 (R) BOTH_RIGHT**: No effect in Step 4, but may vary in other BOTH_RIGHT scenarios.

## Evidence
- **Trajectory H03** confirms the rules for K1 (BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (SPLIT).  
- **Goal achieved** in Step 5 via K2's rule.  
- **Untested cases** include K1 (SPLIT) and K3 (BOTH_RIGHT) in other configurations.
```
