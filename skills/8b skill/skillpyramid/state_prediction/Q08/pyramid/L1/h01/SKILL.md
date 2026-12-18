---
name: state-prediction-q08-h01
description: |
  Skill: Key-Specific Rearrangement Rules for K1, K2, K3 with Position-Based Logic
---

# Key-Specific Rearrangement Rules for K1, K2, K3

## Purpose
Apply color-specific transformations to the queue based on card positions, using shared position-based logic for case determination.

## When to Use
- When executing actions for keys K1 (G), K2 (R), or K3 (B)
- After determining the position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) via shared logic
- When the queue contains exactly two cards of the target color

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to key (K1, K2, K3)
- Pre-determined position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) from shared logic

## Workflow
1. **Reuse Position Logic**: [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. **Apply Key-Specific Rules**:
   - **K1 (G)**:
     - **Both_RIGHT**: Move left G to position 1, right G remains
     - **SPLIT**: Move left G to position 1, right G to position 6
   - **K2 (R)**:
     - **Both_RIGHT**: Swap R card positions
     - **SPLIT**: Move left R to position 2, right R remains
   - **K3 (B)**:
     - **Both_RIGHT**: Swap B card positions
     - **SPLIT**: Move left B to position 1, right B to position 4

## Verification
- Confirm position case matches shared logic output
- Validate key-specific transformations align with defined rules
- Ensure queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Cannot be used without pre-determined position case
- Key-specific rules override shared logic transformations

## Output
- Modified queue state after applying key-specific transformations
