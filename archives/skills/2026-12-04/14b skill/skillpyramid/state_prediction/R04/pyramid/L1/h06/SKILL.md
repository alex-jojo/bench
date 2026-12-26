---
name: state-prediction-r04-h06
description: |
  Skill: Button Press Effects Based on Station Relationships
---

### Skill: Button Press Effects Based on Station Relationships

**Observed Rules:**
1. **K3 (BE) Button:**
   - If **B and E are disconnected**, pressing K3 **adds DE**.
   - If **B and E are indirectly connected**, pressing K3 **adds AC**.

2. **K1 (AB) Button:**
   - If **A and B are directly connected**, pressing K1 **adds CE**.

3. **K2 (CD) Button:**
   - If **C and D are directly connected**, pressing K2 **removes AB**.

**Applicability:**
- These rules apply to the observed trajectory **H06**. The effects depend on the **pre-press relationship** (direct/indirect/disconnected) between the inspection pair for each button.
- For example, **K3** toggles different tracks depending on whether **B and E** are disconnected or indirectly connected.

**Workflow:**
- [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle inspection pair track based on pre-press relationship]
- Execute the toggle operation for the button's assigned inspection pair (AB for K1, CD for K2, BE for K3)
- Note: Secondary track modifications (e.g., adding CE/DE/AC) are not handled by the reused skill and remain as observed exceptions

**Unresolved Cases:**
- No evidence yet confirms whether **K3** would remove DE or AC in different states (e.g., if B and E are directly connected).
- The behavior of **K1** and **K2** under other relationships (e.g., indirect or disconnected) remains untested in this trajectory.

**Constraints / Guardrails:**
- Secondary track modifications (e.g., adding CE/DE/AC) are not part of the reused toggle logic
- Assumes inspection pair relationship classification is accurate
- Does not account for conflicting behaviors observed in some trajectories

**Citations:**
- Trajectory H06: 
  - Step 1: K3 adds DE (B and E disconnected).
  - Step 2: K3 adds AC (B and E indirectly connected via C-D-E).
  - Step 3: K1 adds CE (A and B directly connected).
  - Step 4: K2 removes AB (C and D directly connected).
