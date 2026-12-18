---
name: state-prediction-q08-h12
description: |
  Skill: Key-Specific Rearrangement with Position-Based Logic
---

# Key-Specific Rearrangement with Position-Based Logic

## Purpose
Apply color-specific transformations to the queue based on card positions using a shared position analysis skill.

## When to Use
- When executing key presses (K1, K2, K3) with associated colors (G, R, B)
- When the queue contains exactly two cards of the target color
- When position-based transformations are required for the color's card placement

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) based on the pressed key
- Key identifier (K1, K2, or K3) for color mapping

## Workflow
1. **Identify Color**: Map the pressed key to its associated color (K1→G, K2→R, K3→B).
2. **Analyze Positions**: Use [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to determine card placement (BOTH_LEFT/BOTH_RIGHT/SPLIT).
3. **Apply Key-Specific Rules**:
   - **K1 (G)**:
     - **SPLIT**: [reuse skill: card-position-based-rearrangement | when: split-case | provides: half-swap]
     - **BOTH_LEFT**: [reuse skill: card-position-based-rearrangement | when: both-left | provides: right-to-end]
     - **BOTH_RIGHT**: [reuse skill: card-position-based-rearrangement | when: both-right | provides: swap-cards]
   - **K2 (R)**:
     - **BOTH_RIGHT**: [reuse skill: card-position-based-rearrangement | when: both-right | provides: swap-cards]
     - **SPLIT**: [reuse skill: card-position-based-rearrangement | when: split-case | provides: half-swap]
     - **BOTH_LEFT**: [reuse skill: card-position-based-rearrangement | when: both-left | provides: right-to-end]
   - **K3 (B)**:
     - **BOTH_LEFT**: [reuse skill: card-position-based-rearrangement | when: both-left | provides: right-to-end]
     - **BOTH_RIGHT**: [reuse skill: card-position-based-rearrangement | when: both-right | provides: swap-cards]
     - **SPLIT**: [reuse skill: card-position-based-rearrangement | when: split-case | provides: half-swap]

## Verification
- Confirm position analysis matches expected cases (BOTH_LEFT/BOTH_RIGHT/SPLIT)
- Validate that transformations align with key-specific rules
- Ensure queue length remains 6 cards after operations

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Cannot handle ambiguous position cases (e.g., overlapping halves)
- Preserves non-target cards unless modified by higher-level rules

## Output
- Modified queue state after applying key-specific position transformations
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
