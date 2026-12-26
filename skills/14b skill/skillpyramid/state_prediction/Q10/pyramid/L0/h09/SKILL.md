---
name: state-prediction-q10-h09
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K2 (B):**
  - **BOTH_RIGHT**: Move the first blue card to position 1, shifting the rest right (e.g., H09 Step 1: `["G68", "R81", "G98", "B6", "B42", "R3"]` → `["B6", "G68", "R81", "G98", "B42", "R3"]`).
  - **BOTH_LEFT**: Swap positions 3 and 5 (e.g., H09 Step 3: `["B42", "B6", "G68", "R81", "G98", "R3"]` → `["B42", "B6", "G98", "R81", "G68", "R3"]`).

- **K3 (R):**
  - **SPLIT**: Swap positions 1 and 5 (e.g., H09 Step 2: `["B6", "G68", "R81", "G98", "B42", "R3"]` → `["B42", "B6", "G68", "R81", "G98", "R3"]`).
  - **BOTH_RIGHT**: Swap positions 2 and 6 (e.g., H09 Step 4: `["B42", "B6", "G98", "R81", "G68", "R3"]` → `["B42", "R3", "G98", "R81", "G68", "B6"]`).

**Applicability:**
- These rules apply when the inspected color’s cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- The rules are derived from H09’s steps, where each key press and case combination produced consistent rearrangements.

**Unresolved Cases:**
- **K3 (R) with BOTH_LEFT**: Not tested in this trajectory; the effect is unknown.
- **K1 (G)**: No steps involving K1 are recorded, so its rules are untested.
