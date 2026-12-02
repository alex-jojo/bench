---
name: split-case-right-to-left
description: |
  Moves the right card of the inspected color from the right half to the left half during SPLIT configuration
---

### Purpose
Executes the SPLIT case rearrangement by relocating the right card of the inspected color to the left half.

### When to Use
- When a key (K1, K2, or K3) is pressed for a color (R, G, or B) in a SPLIT configuration (one card in left half, one in right half).

### Inputs / Expected Context
- A queue of six distinct cards with two cards of the inspected color in positions 1–3 (left half) and 4–6 (right half).

### Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).
2. Confirm the color is in a SPLIT configuration (one card in left half, one in right half).
3. Move the right card (in positions 4–6) to the left half (positions 1–3), preserving the left card's position.
4. Adjust the queue to reflect the new arrangement.

### Verification
- Check that the right card of the inspected color has moved from the right half to the left half.
- Ensure the left card remains in its original position within the left half.

### Constraints / Guardrails
- Only applicable to SPLIT configurations; does not handle BOTH_LEFT, BOTH_RIGHT, or untested cases.
- Assumes consistent behavior across keys and colors as observed in trajectories.

### Output
- A queue where the right card of the inspected color is relocated to the left half, maintaining the left card's position.

[reuse skill: split-case-right-to-left | when: split-case-right-to-left | provides: moves right card of inspected color to left half]
