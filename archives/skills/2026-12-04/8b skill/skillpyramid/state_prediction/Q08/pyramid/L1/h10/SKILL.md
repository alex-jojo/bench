---
name: state-prediction-q08-h10
description: |
  Apply position-case-based card movement rules for key presses by delegating position detection and rearrangement to a shared skill
---

### Provisional Skill: Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (G)**: Trigger position-case detection and movement for green cards.
2. **K2 (R)**: Trigger position-case detection and movement for red cards.
3. **K3 (B)**: Trigger position-case detection and movement for blue cards.

**Unresolved Cases:**  
- **K1 (G) in BOTH_RIGHT or SPLIT**  
- **K2 (R) in BOTH_LEFT or SPLIT**  
- **K3 (B) in BOTH_LEFT or BOTH_RIGHT**  

These cases remain untested and could have different rules. The observed rules apply only to the specific scenarios in the trajectory.

## Purpose
Apply position-case-based card movement rules for key presses by delegating position detection and rearrangement to a shared skill.

## When to Use
- When initiating a key press for a color (G, R, B) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Determine Key and Color**: Identify the key (e.g., K1) and its associated color (e.g., G).
2. [reuse skill: detect-position-case-and-move | when: determined key and color | provides: position case detection and movement]
3. **Return Updated Queue**: The shared skill provides the updated queue state after applying the movement based on the detected position case.

## Verification
- Confirm the movement aligns with the detected position case.
- Ensure the queue state reflects the applied rearrangement.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.
