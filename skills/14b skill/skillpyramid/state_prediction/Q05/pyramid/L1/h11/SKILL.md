---
name: state-prediction-q05-h11
description: |
  Skill: Q05 Card Rearrangement Rules with Reuse
---

### Skill: Q05 Card Rearrangement Rules with Reuse

**Supported Rules:**

1. **K1 (B - Blue):**
   - **BOTH_RIGHT**: [reuse skill: color-branch-rearrangement | when: K1 and branch BOTH_RIGHT | provides: move leftmost blue card to position 1, shift rest right]
     *(Observed in H11: B40 moved from position 4 to 1.)*

2. **K2 (R - Red):**
   - **BOTH_RIGHT**: [reuse skill: color-branch-rearrangement | when: K2 and branch BOTH_RIGHT | provides: swap positions 2 and 4]
     *(Observed in H11: R63 moved from position 4 to 2, G80 moved from 2 to 4.)*
   - **BOTH_LEFT**: [reuse skill: color-branch-rearrangement | when: K2 and branch BOTH_LEFT | provides: move first red card (position 1) to position 2, last card (position 6) to position 1]
     *(Observed in H11: R74 moved from 1 to 2, B44 moved from 6 to 1.)*

3. **K3 (G - Green):**
   - **SPLIT**: [reuse skill: color-branch-rearrangement | when: K3 and branch SPLIT | provides: move card at position 5 to position 1, shift green cards right]
     *(Observed in H11: R74 moved from 5 to 1; G57 and G80 shifted to positions 4–5.)*

**Unresolved Cases:**  
- No evidence for K3 when green cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K1 when blue cards are split (SPLIT) or BOTH_LEFT.  
- K2 rules for SPLIT branch (if applicable) are untested.

**Applicability:**  
These rules apply to the observed transitions in H11. Other scenarios require further testing.

## Workflow
1. Identify the inspected color based on the pressed key (K1: B, K2: R, K3: G)
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color's cards
3. [reuse skill: color-branch-rearrangement | when: key and branch type | provides: execute key-specific permutation for identified branch type]
