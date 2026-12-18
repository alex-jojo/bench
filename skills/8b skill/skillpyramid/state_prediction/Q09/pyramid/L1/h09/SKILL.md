---
name: state-prediction-q09-h09
description: |
  Skill: Apply color-specific card movement rules for keys K2 (Blue) and K3 (Green) using position-based rearrangement framework
---

## Purpose
Apply color-specific card movement rules for keys K2 (Blue) and K3 (Green) using a shared position-based rearrangement framework.

## When to Use
When determining the rearrangement of cards for keys K2 and K3 based on their relative positions in the queue.

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (B for Blue, G for Green)
- Case type (split, both-left, both-right)

## Workflow
[reuse skill: position-based-rearrangement | when: identifying position cases | provides: general movement framework]
1. **Color-specific execution:**
   - For **Blue (K2)**:
     - BOTH_LEFT: Move both cards to positions 1 and 6
     - SPLIT: Move left card to position 5, keep right card in place
   - For **Green (K3)**:
     - BOTH_LEFT: Shift both cards right by 1 position
     - SPLIT: Move right card left by 1 position

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented via this skill
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to color-specific position-based rules for the identified case.
