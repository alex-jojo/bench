---
name: state-prediction-q05-h02
description: |
  Skill: Rearrangement Rules Based on Color Positioning with Reuse
---

# Skill: Rearrangement Rules Based on Color Positioning with Reuse  

## Purpose
Apply color-position-based rearrangement rules for specific color-key combinations while retaining task-specific logic for unresolved cases.

## When to Use
- When predicting state transitions in trajectory H02
- When handling color-position combinations with known rules (K1/B, K2/R, K3/G)
- When encountering unresolved cases requiring further experimentation

## Inputs / Expected Context
- Queue state with six distinct cards
- Color-key associations (K1/B, K2/R, K3/G)
- Observed positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **For K2 (Red) - BOTH_LEFT**: [reuse skill: color-position-rearrangement | when: K2/R and BOTH_LEFT | provides: position-based color rearrangement]
2. **For K3 (Green) - SPLIT**: [reuse skill: color-position-rearrangement | when: K3/G and SPLIT | provides: position-based color rearrangement]
3. **For K1 (Blue) - BOTH_LEFT**: [reuse skill: color-position-rearrangement | when: K1/B and BOTH_LEFT | provides: position-based color rearrangement]
4. **For unresolved cases**:
   - K2 (Red) - BOTH_RIGHT: Requires additional experimentation
   - K3 (Green) - BOTH_RIGHT: Requires additional experimentation
   - K1 (Blue) - SPLIT: Requires additional experimentation

## Verification
- Confirm resolved cases follow the color-position-rearrangement rules
- Validate unresolved cases against trajectory H02's terminal reward
- Ensure action costs are applied for all operations

## Constraints / Guardrails
- Only applies to the specific color-position combinations observed in H02
- Unresolved cases must be handled through separate experimentation
- Maintains task-specific logic for edge cases not covered by the shared skill

## Output
Predicted state transitions with resolved cases following color-position-rearrangement rules and unresolved cases flagged for further analysis
