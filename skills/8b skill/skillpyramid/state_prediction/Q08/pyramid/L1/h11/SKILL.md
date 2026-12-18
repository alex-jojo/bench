---
name: state-prediction-q08-h11
description: |
  Applies key-specific rearrangement rules after position analysis using card-position-based-rearrangement
---

# Key-Specific Rearrangement Rules

## Purpose
Applies color-based transformation rules for keys K1 (G), K2 (R), and K3 (B) after determining card positions via shared logic.

## When to Use
- After identifying color positions via card-position-based-rearrangement
- When applying key-specific transformation rules for G, R, or B

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B)
- Key identifier (K1, K2, or K3)
- Position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) from shared analysis

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. **For K2 (R):**
   - BOTH_LEFT: Right R card moves to position 6, left remains
   - SPLIT: Left R card moves to 6, right R card moves left by 1
3. **For K1 (G):**
   - SPLIT: Left G card moves to 1, right G card moves to 6 (unresolved interaction with non-G cards)
4. **For K3 (B):**  
   - No applicable cases observed in trajectory data

## Verification
- Confirm position transformations match defined rules
- Validate that non-target cards are not modified unless specified
- Ensure queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of target color
- K1's SPLIT rule has unresolved non-G card interactions
- K3 rules cannot be validated due to lack of observed cases
- Cannot be used when color cards are in ambiguous positions

## Output
- Modified queue state after applying key-specific transformations
