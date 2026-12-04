---
name: state-prediction-tk09-h16
description: |
  Skill: V3 Behavior When C < D (Delegates to Valve Comparison Logic)
---

### Skill: V3 Behavior When C < D

**Observations from Trajectory H16:**
- **Steps 3 & 4:** When V3 is opened and C is **LOW** compared to D (C=6, D=12 and C=6, D=13), the **right tank (D)** increases by **+1**. This pattern is consistent across both instances.

**Supported Rule:**
- **If C < D (LOW comparison for V3), opening V3 increases D by +1 and leaves C unchanged.**

**Applicability:**
- This rule applies when V3 is opened and the comparison between C and D is **LOW**.

**Unresolved Cases:**
- **V2 Behavior:** The observed steps for V2 (Steps 1 & 2) show D increasing by +1 when B is LOW compared to C, which contradicts the valve's assignment (V2 affects B and C). This inconsistency suggests a data anomaly or untested valve behavior requiring further validation.

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: V3 is opened | provides: applies predefined changes based on C and D comparison]
2. Verify the resulting levels match the expected outcome of D increasing by +1 when C < D.

## Verification
- Confirm the reuse reference correctly applies the predefined effect rule for V3's LOW state.
- Validate that D increases by +1 and no other tanks change when C < D.
- Ensure no tank levels fall below zero after clamping.
