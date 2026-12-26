---
name: state-prediction-q05-h18
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

### Skill for Instance Q05

**Observed Key Press Behaviors:**

1. **K3 (G inspection):**
   - Fully defined rules exist for all branch types (BOTH_LEFT, BOTH_RIGHT, SPLIT). These are implemented via the color-branch-rearrangement base skill.

2. **K1 (B inspection):**
   - Only the **BOTH_RIGHT** branch is confirmed (leftmost B moves to position 1). Other branches (BOTH_LEFT, SPLIT) are untested and not generalized.

**Unresolved Cases:**
- K1’s behavior in **BOTH_LEFT** or **SPLIT** scenarios remains undefined due to lack of observed data. The single confirmed case (BOTH_RIGHT) is implemented via the base skill but should not be extrapolated.

**Evidence from Trajectory H18:**
- K3’s rules are fully validated through transitions in steps 1, 2, and 4.
- K1’s action in step 3 confirms the movement of the leftmost B to position 1 under the BOTH_RIGHT branch.

**Application:**
[reuse skill: color-branch-rearrangement | when: key press with defined branch type | provides: queue rearrangement based on color and branch]
- For **K3**, all branch types are supported by the base skill.
- For **K1**, only the **BOTH_RIGHT** branch is currently supported; other branches are untested and should not be assumed.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. For **K3 (G inspection)**, use the color-branch-rearrangement skill to execute permutations for all supported branch types (BOTH_LEFT, BOTH_RIGHT, SPLIT).
2. For **K1 (B inspection)**, use the color-branch-rearrangement skill **only for the confirmed BOTH_RIGHT branch**. Other branch types are not supported due to untested behavior.

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for:
- K3 (all branch types) via the base skill
- K1 (BOTH_RIGHT branch) via the base skill

## Constraints / Guardrails
- The base skill does not handle edge cases where branch types cannot be determined.
- K1’s behavior in untested branches (BOTH_LEFT, SPLIT) is unknown and should not be generalized.
- This skill assumes the base skill’s correctness for K3 and the confirmed K1 case.

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type, as defined by the color-branch-rearrangement skill.
