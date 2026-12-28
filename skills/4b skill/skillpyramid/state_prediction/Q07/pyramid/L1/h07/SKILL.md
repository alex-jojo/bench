---
name: state-prediction-q07-h07
description: |
  Predicts outcomes of key presses based on color card positions and rearrangement rules.
---

# State Prediction Q07 H07

## Purpose
Predicts the effects of key presses on card queues based on color position relationships.

## When to Use
- When analyzing key press outcomes for color-based rearrangement tasks.
- When evaluating trajectories with split, both-left, or both-right card positions.

## Inputs / Expected Context
- Current queue of six cards.
- Key pressed (K1, K2, or K3).
- Color of the key (B, R, or G).
- Positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: color card rearrangement]

## Verification
- Confirm that the key-press-rearrangement skill correctly applies rules for the key's color position.
- Validate that the queue reflects the expected rearrangement after the key press.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The key press must follow the specified position-based rearrangement rules.

## Output
Predicted queue state after applying key press rules, with verification of rearrangement outcomes.
