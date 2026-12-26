---
name: state-prediction-q09-h15
description: |
  Skill: Rearrangement Rules for Q09 with K3 Split Optimization
---

# Rearrangement Rules for Q09

## Purpose
Apply color-specific queue rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) based on card distribution patterns.

## When to Use
Triggered during card queue manipulation tasks where specific color pairs are detected in split or grouped configurations.

## Inputs / Expected Context
- Six distinct card queue with positions 1–6
- Inspection color (K1, K2, K3) and branch type (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by card positions

## Workflow
### Supported Rules:
- **K1 (Red):**  
  - **BOTH_LEFT**: When both red cards are in positions 1–3, the second red card (position 3) is moved to position 6, and the rest of the queue shifts left.  
  - *Evidence*: Step 5 of H15 (before: [R16, B23, R43, ...] → after: [R16, G30, G57, ...]).

- **K2 (Blue):**  
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, the second blue card (position 2 or 3) is moved to position 6, and the rest of the queue shifts left.  
  - *Evidence*: Steps 1–2 of H15 (before: [B23, R16, B32, ...] → after: [B23, B32, R43, ...]; then [B23, R43, G57, ...]).

- **K3 (Green):**  
  - **SPLIT**: [reuse skill: k3-green-split-rearrangement | when: split green cards | provides: move left green to 4 and right green to 6]  
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, the first green card (position 4) moves to position 2, and the rest shift left.  
  - *Evidence*: Step 4 of H15 (before: [B23, R43, G30, R16, ...] → after: [B23, G30, R43, ...]).

## Verification
- Confirm rule-specific outcomes match documented evidence
- For K3 SPLIT: Verify green cards are in positions 4 and 6 with no other position changes

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Avoid assuming behavior for untested branches (e.g., K1 SPLIT, K3 BOTH_LEFT)
- K3 SPLIT now uses atomic operation with verified position mapping

## Output
Queue state transformed according to applied rearrangement rule with minimal position changes
