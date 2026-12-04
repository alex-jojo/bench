---
name: state-prediction-q07-h05
description: |
  Provisional Skill for Instance Q07 with Reused Color Positional Logic
---

### Provisional Skill for Instance Q07

**Supported Rules:**
- **K1 (B - Blue):**  
  When the two blue cards are **SPLIT** (one in positions 1–3, one in 4–6), the **right blue card moves left by one position**, and the **left blue card moves to the end** (position 6).  
  *Evidence:* Step 2 of trajectory H05. Before: B75 (pos 3), B87 (pos 4); After: B87 (pos 3), B75 (pos 6).

- **K2 (R - Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6): The **first non-red card (leftmost non-R)** moves to the end (position 6).  
    *Evidence:* Step 3 of H05. Before: R22 (pos 4), R81 (pos 5); After: G72 (pos 6).  
  - **SPLIT** (one red in 1–3, one in 4–6): The **leftmost non-red card (B75)** moves to the front (position 1).  
    *Evidence:* Step 4 of H05. Before: R22 (pos 3), R81 (pos 4); After: B75 (pos 1).

- **K3 (G - Green):**  
  When the two green cards are **BOTH_LEFT** (positions 1–3), they are **moved to the front** (positions 1–2), and the rest of the queue shifts right.  
  *Evidence:* Step 1 of H05. Before: G40 (pos 2), G72 (pos 3); After: G40 (pos 1), G72 (pos 2).

**Applicability:**  
- These rules apply to the observed cases in trajectory H05.  
- **Unresolved Cases:**  
  - No evidence for K1 (B) when both are in the same half (BOTH_LEFT or BOTH_RIGHT).  
  - No evidence for K3 (G) when split or both in the right.  
  - No evidence for K2 (R) when both are in the left.  

**Unruled Possibilities:**  
- Other configurations (e.g., K1 with both B cards in the right) remain untested.  
- The rule for K2 (R) when both are in the left is unknown.  

**Citations:**  
- Trajectory H05, steps 1–4.

## Workflow
1. [reuse skill: color-positional-rearrangement | when: detecting color distribution case | provides: case classification (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. Based on the detected case and key-specific rules:
   - For **K1 (B - Blue)**:
     - If **SPLIT**: Move the right blue card left by one position and the left blue card to position 6.
   - For **K2 (R - Red)**:
     - If **BOTH_RIGHT**: Move the leftmost non-red card to position 6.
     - If **SPLIT**: Move the leftmost non-red card to position 1.
   - For **K3 (G - Green)**:
     - If **BOTH_LEFT**: Move both green cards to positions 1–2, shifting others right.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Specific transformations are instance-dependent and must follow the rules defined in this skill.
