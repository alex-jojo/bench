---
name: state-prediction-q08-h03
description: |
  Skill: Key-Specific Rearrangement Rules for Q08 Using Position-Based Logic
---

# Key-Specific Rearrangement Rules for Q08

## Purpose
Apply color-specific transformation rules for keys K1 (G), K2 (R), and K3 (B) using position-based logic to rearrange the queue.

## When to Use
- When executing a press action for a key associated with a specific color (G, R, or B)
- When the queue contains exactly two cards of the target color
- When position-based transformations are required for the color's cards

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to the key (K1, K2, K3)
- Action budget and target state constraints

## Workflow
1. **Detect Color**: Identify the target color based on the key (K1: G, K2: R, K3: B).
2. **Reuse Position Logic**: Delegate to the card-position-based-rearrangement skill to determine the card positions and case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
3. **Apply Key-Specific Rules**:
   - **K1 (G)**: Use position logic with overrides for unresolved cases (e.g., BOTH_LEFT, SPLIT).
   - **K2 (R)**: Use position logic with overrides for unresolved cases (e.g., BOTH_LEFT, SPLIT).
   - **K3 (B)**: Use position logic with overrides for unresolved cases (e.g., BOTH_LEFT, SPLIT).
4. **Execute Transformation**: Modify the queue according to the determined case and key-specific rules.

## Verification
- Confirm the queue state after applying transformations.
- Validate that the transformation follows the defined case rules and key-specific overrides.
- Ensure the queue length remains 6 cards and the target state is achievable within the budget.

## Constraints / Guardrails
- Requires exactly two cards of the target color in the queue.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).
- Key-specific overrides must be explicitly defined for unresolved cases.

## Output
- Modified queue state after applying key-specific position-based transformations
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
