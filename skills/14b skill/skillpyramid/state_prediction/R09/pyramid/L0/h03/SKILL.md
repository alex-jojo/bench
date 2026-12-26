---
name: state-prediction-r09-h03
description: |
  Provisional Skill for Button Actions in Trajectory H03
---

### Provisional Skill for Button Actions in Trajectory H03

**Observed Rules:**
- **K1 (AB):**
  - **If the relationship between A and B is *indirect* (e.g., A-D-B),** pressing K1 **adds the direct track AB** (e.g., step 4).
  - **If the relationship is *disconnected*,** pressing K1 **removes a track connected to A** (e.g., AE in step 2).
  - **If the relationship is *direct* (AB present),** pressing K1 **adds a track connected to A or B** (e.g., DE in step 5, though this is ambiguous).

- **K2 (CD):**
  - **If the relationship between C and D is *direct* (CD present),** pressing K2 **removes CD** (e.g., step 1).
  - **If the relationship is *disconnected*,** pressing K2 **adds a track connected to D** (e.g., BD in step 3).
  - **If the relationship is *indirect* (e.g., C-E-D),** pressing K2 **adds a track connected to C** (e.g., AC in step 6).

- **K3 (BE):**
  - **If the relationship between B and E is *indirect* (e.g., B-D-E),** pressing K3 **removes a track connected to C** (e.g., AC in step 7, though this is speculative).

**Unresolved Cases:**
- The exact target track for K1 when the relationship is *direct* (step 5) or K3 when the relationship is *disconnected* remains unclear. These cases are untested and require further evidence.
- The edit for K2 when the relationship is *indirect* (AC in step 6) and K1 when the relationship is *disconnected* (AE in step 2) may depend on the current map state, not just the relationship.

**Citations:**
- **K1 indirect → AB added:** Step 4 (before: AD, BD, CE; after: AB added).
- **K2 direct → CD removed:** Step 1 (before: CD present; after: CD removed).
- **K2 disconnected → BD added:** Step 3 (before: CD disconnected; after: BD added).
- **K3 indirect → AC removed:** Step 7 (before: BE indirect; after: AC removed).

**Note:** This skill is provisional and applies only to the observed trajectory. Unresolved cases (e.g., K1 direct, K3 disconnected) require additional testing.
