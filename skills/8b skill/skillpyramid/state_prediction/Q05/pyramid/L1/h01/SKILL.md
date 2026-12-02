---
name: state-prediction-q05-h01
description: |
  Delegates color-position-based rearrangement to standardized skill
---

### Skill: Color Position-Based Rearrangement Delegate  
**Rules:**  
1. [reuse skill: color-position-rearrangement | when: color and positional state identified | provides: standardized rearrangement]  
2. Cost one action regardless of whether the queue changes.  

**Applicability:**  
- The rules apply when the key press is associated with the color inspected by the key (e.g., K1 for blue, K2 for red, K3 for green).  

**Unresolved Cases:**  
- **Ambiguity in SPLIT behavior:** In the trajectory, pressing K3 (green) when cards were split (positions 1 and 5) resulted in one card moving left and the other staying. This may indicate a partial swap or priority-based movement, but the exact mechanism is not fully determined by the evidence.  
- **Untested edge cases:** The rules assume consistent behavior across all instances, but the trajectory does not cover scenarios where multiple colors are in the same half or overlapping positions.  

**Evidence:**  
- Trajectory **H01** demonstrates the rules for BOTH_LEFT (K1 in step 4), BOTH_RIGHT (K2 in step 1), and SPLIT (K3 in step 3).  
- The terminal reward of 0 confirms the rules were applied but did not achieve the goal, highlighting the need for further steps.  

**Alternative Explanations:**  
- The observed behavior might involve prioritizing specific card IDs (e.g., moving the leftmost card first) or other unobserved logic. However, the rules above are supported by the trajectory and align with the observed transitions.

## Purpose
Rearrange two cards of a given color based on their current positional state by delegating to standardized rules.

## When to Use
- When a key press is associated with a color (K1/B, K2/R, K3/G)
- When the two cards of the color are in positions 1–3 (BOTH_LEFT), 4–6 (BOTH_RIGHT), or split (one in each half)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press associated with a color (K1, K2, or K3)
- The positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-rearrangement | when: color and positional state identified | provides: standardized rearrangement]
2. Cost one action regardless of whether the queue changes.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the rearrangement follows the rule for the identified state.
- Verify the action cost is applied.

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule.
- The action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and positional state.

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules.
