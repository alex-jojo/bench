---
name: state-prediction-q05-h18
description: |
  Skill that delegates color-position rearrangement to a shared skill while retaining trajectory-specific applicability notes.
---

### Skill:  
**Applicability:**  
These rules are supported by trajectory **H18**, where:  
- Pressing **K3** when both G cards were in the right half (positions 4–6) moved the left G card to the front (step 1).  
- Pressing **K3** when G cards were split (positions 1 and 5) swapped them (step 2).  
- Pressing **K1** when both B cards were in the right half (positions 4–6) moved the left B card to the front (step 3).  

**Unresolved Cases:**  
- The exact behavior for **K3** when both G cards are in the left half (e.g., step 4) remains untested.  
- Alternative explanations for **K3**’s SPLIT case (e.g., moving the left G card to the right half) could exist.  

**Caveats:**  
A single example (H18) does not establish universal rules. Other scenarios may require further testing.

[reuse skill: color-position-rearrangement | when: positional state is BOTH_LEFT/BOTH_RIGHT/SPLIT | provides: standardized color-position rearrangement]

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT).
3. **Delegate rearrangement** to the standardized color-position-rearrangement skill based on the identified state.
4. **Cost one action** regardless of queue changes.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the rearrangement follows the rule for the identified state (as defined in color-position-rearrangement).
- Verify the action cost is applied.

## Constraints / Guardrails
- Relies on consistent behavior from the color-position-rearrangement skill for the same color and positional state.
- The action costs one action even if the queue remains unchanged.
- This skill assumes the shared rules are correctly implemented in color-position-rearrangement.
