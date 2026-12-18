---
name: state-prediction-tk09-h05
description: |
  Skill: Valve Rule Inference from Trajectory H05
---

### Skill: Valve Rule Inference from Trajectory H05

#### Supported Rules
1. **Valve V1**:
   - **Comparison Case**: HIGH (A > B)
     - **Delta Vector**: `[0, -1, +1, +1]`
     - **Applicability**: When A > B, opening V1 reduces B by 1, increases C and D by 1 each.
     - **Observation**: Confirmed in steps 1–3 of trajectory H05, where A > B consistently (8 > 7, 8 > 6, 8 > 5) and the delta vector applied matches the observed changes.

2. **Valve V2**:
   - **Comparison Case**: LOW (B < C)
     - **Delta Vector**: `[0, 0, 0, +1]`
     - **Applicability**: When B < C, opening V2 increases D by 1.
     - **Observation**: Confirmed in step 4 of trajectory H05, where B=4 < C=11, and D increased from 7 to 8.

#### Unresolved Cases
- **Valve V1**:
  - **Comparison Cases**: EQUAL (A = B) or LOW (A < B)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests HIGH.
- **Valve V2**:
  - **Comparison Cases**: EQUAL (B = C) or HIGH (B > C)
    - **Uncertain**: No data exists to determine deltas for these cases. The trajectory only tests LOW.

#### Key Evidence
- **Trajectory H05**:
  - Steps 1–3: V1 opened three times with A > B, confirming the HIGH rule.
  - Step 4: V2 opened once with B < C, confirming the LOW rule.
- **Consistency**: All deltas applied simultaneously and reset to zero if negative, as per the problem's constraints.

#### Notes
- The delta vectors for V1 and V2 apply to **all four tanks** (A–D) regardless of valve connections, implying non-local effects. This contradicts intuitive expectations but is enforced by the problem's rules.
- The success of the trajectory (reward=1) validates the inferred rules but does not rule out alternative explanations for untested cases.
