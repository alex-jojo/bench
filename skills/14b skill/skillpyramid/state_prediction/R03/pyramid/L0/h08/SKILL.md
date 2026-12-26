---
name: state-prediction-r03-h08
description: |
  Skill: Button Press Effects and Relationships
---

### Skill: Button Press Effects and Relationships

**Observed Rules:**
- **K1 (AB):**
  - When **A and B are disconnected**, pressing K1 **adds AC** (Trajectory H08, Step 1).
  - When **A and B are indirectly connected** (via C), pressing K1 **removes BE** (Trajectory H08, Step 3).

- **K2 (CD):**
  - When **C and D are indirectly connected** (via A), pressing K2 **adds CD** (Trajectory H08, Step 2).
  - When **C and D are directly connected**, pressing K2 **adds AE** (Trajectory H08, Step 6).

- **K3 (BE):**
  - When **B and E are indirectly connected** (via C), pressing K3 **removes BC** (Trajectory H08, Step 4).
  - When **B and E are disconnected**, pressing K3 **adds DE** (Trajectory H08, Step 5).

**Applicability and Uncertainties:**
- These rules are derived from the observed trajectory and are consistent with the provided steps. However, **untested cases** (e.g., K1 with direct A–B, K2 with disconnected C–D, K3 with direct B–E) remain unverified.
- The edits **do not always target the inspection pair’s stations** (e.g., K1 adds AC instead of AB). The target track appears to depend on the current map state and the relationship between the inspection pair.
- **No rule table** was provided, so these are **provisional and context-dependent**. Further data would be needed to confirm generalization.
