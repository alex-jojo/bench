---
name: state-prediction-tk01-h16
description: |
  Skill: Valve Rule Inference from Trajectory H16
---

### Skill: Valve Rule Inference from Trajectory H16

**Supported Rules:**
- **Valve V1**:
  - **Comparison Case: HIGH (A > B)** → Delta: `[+1, 0, +1, 0]`
    - Example: Initial `[8,5,10,9]` → `[9,5,11,9]` (A and C increase by 1).
- **Valve V2**:
  - **Comparison Case: LOW (B < C)** → Delta: `[0, -1, +1, -1]`
    - Example: Initial `[9,5,11,9]` → `[9,4,12,8]` (B and C change by -1 and +1, D by -1).

**Applicability:**
- Rules apply only to the specified comparison cases observed in the trajectory. Other cases (EQUAL, HIGH for V2, etc.) are **untested** and cannot be inferred from this data.

**Unresolved Cases:**
- **Valve V1**:
  - **EQUAL (A = B)**: No evidence in trajectory.
  - **LOW (A < B)**: No evidence in trajectory.
- **Valve V2**:
  - **EQUAL (B = C)**: No evidence in trajectory.
  - **HIGH (B > C)**: No evidence in trajectory.
- **Valve V3**: Not tested in this instance.

**Observations:**
- The trajectory confirms that **V1's HIGH case** and **V2's LOW case** produce consistent deltas. Other cases remain unexplored, so their rules cannot be validated or ruled out.
