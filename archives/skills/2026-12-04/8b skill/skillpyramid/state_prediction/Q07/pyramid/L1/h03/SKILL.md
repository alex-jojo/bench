---
name: state-prediction-q07-h03
description: |
  Card Rearrangement via Key Presses with Color-Position Case Handling
---

### Skill: Card Rearrangement via Key Presses with Color-Position Case Handling

**Supported Rules:**
1. **K1 (Blue, B)**:
   - **SPLIT Case**: [reuse skill: color-position-case-handling | when: K1 press with SPLIT case | provides: right-half repositioning]  
     *Example*: Pressing K1 when B cards were split resulted in both being moved to the right half.
   - **Unresolved**: No evidence for BOTH_LEFT/BOTH_RIGHT for K1.

2. **K2 (Red, R)**:
   - **BOTH_LEFT Case**: [reuse skill: color-position-case-handling | when: K2 press with BOTH_LEFT case | provides: right-half swapping]  
     *Example*: Pressing K2 with R cards in the left half swapped them with right-half cards.
   - **Unresolved**: No observations for BOTH_RIGHT/SPLIT for K2.

3. **K3 (Green, G)**:
   - **BOTH_LEFT Case**: [reuse skill: color-position-case-handling | when: K3 press with BOTH_LEFT case | provides: right-half repositioning]  
     *Example*: Pressing K3 with G cards in the left half moved them to the right half.
   - **Unresolved**: No evidence for BOTH_RIGHT/SPLIT for K3.

**Unresolved Cases:**
- K2 in BOTH_RIGHT/SPLIT, K1 in BOTH_LEFT/BOTH_RIGHT, K3 in BOTH_RIGHT/SPLIT remain untested.

**Terminal Outcome**:  
The trajectory failed to reach the goal within the budget (reward 0). However, steps using resolved cases followed the observed rules. The skill assumes consistent behavior per inspection_colors mapping but requires refinement for untested cases.

## Purpose
Determine card rearrangement actions based on color-position cases using a shared classification skill.

## When to Use
- When applying key presses (K1, K2, K3) to rearrange cards based on their color-position cases.
- Before executing any transformation to classify the current card positions.

## Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Target color (B, R, or G) corresponding to the key (K1, K2, K3).
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.

## Workflow
1. **Classify Position Case**: Use [reuse skill: color-position-case-handling | when: color-position classification | provides: case determination] to identify if the target color's cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT.
2. **Apply Transformation**: 
   - For K1 (B): If SPLIT, reposition both cards to the right half.
   - For K2 (R): If BOTH_LEFT, swap with right-half cards.
   - For K3 (G): If BOTH_LEFT, reposition both cards to the right half.
3. **Verify Outcome**: Confirm the queue state matches expected rearrangement rules.

## Verification
- Validate that the case classification aligns with the observed card positions.
- Ensure transformations match documented behavior for resolved cases.

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.

## Output
- Updated queue state after applying color-position-based transformations.
