---
name: state-prediction-q05-h14
description: |
  Skill: Apply SPLIT-specific rearrangement rules for K1 and K2 via color-branch-rearrangement
---

### Skill: Apply SPLIT-specific rearrangement rules for K1 and K2 via color-branch-rearrangement

**Supported Rules:**
1. **K1 (B) - SPLIT**: When both B cards are split, execute [reuse skill: color-branch-rearrangement | when: K1 and SPLIT branch | provides: left rotation by one].
2. **K2 (R) - SPLIT**: When both R cards are split, execute [reuse skill: color-branch-rearrangement | when: K2 and SPLIT branch | provides: swap positions 2 and 5].

**Applicability:**
- These rules apply only when the inspected color’s cards are split (one in left half, one in right half) for K1 or K2.
- **Unresolved cases**: Rules for K1/K2 in `BOTH_LEFT` or `BOTH_RIGHT` branches are handled by the `color-branch-rearrangement` base skill.

**Evidence:**
- Trajectory **H14** confirms the SPLIT rules for K1 and K2.  
- Failed attempts (e.g., H14-6, H14-7) show consistent application of these rules via the base skill.  

**Unresolved Possibilities:**
- `BOTH_LEFT`/`BOTH_RIGHT` cases for K1/K2 are now fully handled by the `color-branch-rearrangement` base skill.
- No data on K3 (G) behavior, as it is managed by the base skill.

**Action Plan:**  
Use the above reuse references for K1 and K2 in SPLIT scenarios. All other branch types are delegated to the base skill for execution.
```

```text
# Apply SPLIT-specific Rearrangement for K1/K2

## Purpose
Execute predefined permutations for K1 (B) and K2 (R) when their respective colors are in a SPLIT branch configuration, delegating branch identification and general execution to the base skill.

## When to Use
When pressing K1 or K2 and the inspected color (B/R) has one card in the left half (positions 1-3) and one in the right half (positions 4-6) of the queue.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R)
- Identified branch type is SPLIT for the inspected color

## Workflow
1. Identify the positions of both cards for the inspected color (B for K1, R for K2)
2. Confirm the branch type is SPLIT (one card in positions 1-3, one in 4-6)
3. Execute the specific permutation for the key and branch type via [reuse skill: color-branch-rearrangement | when: K1/SPLIT or K2/SPLIT | provides: left rotation by one or swap positions 2 and 5]

## Verification
Confirm the queue has been rearranged according to the specific permutation rules for the key and SPLIT branch type, with no unintended modifications.

## Constraints / Guardrails
- Only applicable for K1 (B) and K2 (R) in SPLIT branch configurations
- Relies on `color-branch-rearrangement` for branch identification and execution of other branch types
- Does not handle K3 (G) or edge cases outside SPLIT configuration

## Output
A rearranged queue state following the key-specific permutation rules for the SPLIT branch type
