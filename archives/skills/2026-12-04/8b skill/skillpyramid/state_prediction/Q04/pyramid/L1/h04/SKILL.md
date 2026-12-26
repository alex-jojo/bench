---
name: state-prediction-q04-h04
description: |
  Skill: SPLIT Case Rearrangement using split-case-right-to-left for color keys
---

## Skill: SPLIT Case Rearrangement using split-case-right-to-left for color keys

**Supported Rule:**  
When a key (K1, K2, or K3) is pressed for a color (R, G, or B) and the two cards of that color are in a **SPLIT** configuration (one in positions 1–3, the other in 4–6), pressing the key triggers the [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]. This rule applies consistently for the same key and SPLIT case in this instance.

**Applicability:**  
- Valid for **K1** (R), **K2** (G), and **K3** (B) in the provided trajectory (H04).  
- Observed in all SPLIT cases during the sequence of steps leading to the goal state.  

**Unresolved Cases:**  
- **BOTH_LEFT/BOTH_RIGHT scenarios:** The rule does not specify behavior for these cases. Alternative explanations (e.g., swapping or moving cards to the right half) could exist but are not tested here.  
- **Non-SPLIT cases:** The trajectory does not include steps where cards are both in the left or right half, so the rule’s applicability to these cases remains unverified.  

**Evidence:**  
- Trajectory **H04** (steps 1–6) demonstrates consistent SPLIT rearrangement for all three keys.  
- The terminal reward of **1** confirms the goal state was achieved via these steps.  
- All SPLIT actions moved the right card to the left half without altering the left card’s position.  

**Example:**  
For **K2 (G)** in step 2:  
- Before: G75 (pos 2, left), G19 (pos 6, right) → SPLIT.  
- After: G75 (pos 2, left), G19 (pos 5, left).  
- The right G card (pos 6) moved to pos 5 (left half), while the left G card (pos 2) remained.  

**Caveats:**  
- This rule is specific to the observed trajectory and may not generalize to other instances.  
- The same key and SPLIT case always use the same rearrangement rule in this context.

## Purpose
Executes SPLIT case rearrangement by delegating right card relocation to the shared skill `split-case-right-to-left`.

## When to Use
- When a key (K1, K2, or K3) is pressed for a color (R, G, or B) in a SPLIT configuration (one card in left half, one in right half).

## Inputs / Expected Context
- A queue of six distinct cards with two cards of the inspected color in positions 1–3 (left half) and 4–6 (right half).

## Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).  
2. Confirm the color is in a SPLIT configuration (one card in left half, one in right half).  
3. [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
4. Adjust the queue to reflect the new arrangement based on the shared skill's output.

## Verification
- Check that the right card of the inspected color has moved from the right half to the left half.  
- Ensure the left card remains in its original position within the left half.  

## Constraints / Guardrails
- Only applicable to SPLIT configurations; does not handle BOTH_LEFT, BOTH_RIGHT, or untested cases.  
- Assumes consistent behavior across keys and colors as observed in trajectories.  
- Relies on the external skill `split-case-right-to-left` for SPLIT case execution.  

## Output
- A queue where the right card of the inspected color is relocated to the left half, maintaining the left card's position.
