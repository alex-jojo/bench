---
name: state-prediction-r07-h11
description: |
  Skill: Toggle Inspection Pair Track Based on Relationship
---

### Skill: Toggle Inspection Pair Track Based on Relationship

**Supported Rules:**
- **Direct Relationship:** Pressing a button removes the track between the inspection pair if they are directly connected (e.g., K3 in step 3 removed BE when BE was present).
- **Indirect/Disconnected Relationship:** Pressing a button adds the track between the inspection pair if they are indirectly connected or disconnected (e.g., K3 in step 2 added BE when B and E were indirectly connected via C).

**Applicability:**
- The rule applies to **K1 (AB), K2 (CD), and K3 (BE)** based on the relationship between their assigned stations in the before state.
- Confirmed by:
  - **Step 2 (K3):** BE added (B and E were indirectly connected).
  - **Step 3 (K3):** BE removed (B and E were directly connected).
  - **Step 5 (K2):** CD removed (C and D were directly connected).

**Unresolved Cases:**
- **Step 1 (K1):** AB was direct, but CE (not AB) was added. This contradicts the rule and may indicate an edge case or additional logic not captured in the trajectory.
- **Step 4 (K1):** AB was disconnected, but AC (not AB) was added. This suggests the rule might not universally apply or requires further context.
- **Step 6 (K1):** AB was indirectly connected, but BD (not AB) was removed. This inconsistency may arise from overlapping interactions or unobserved constraints.

**Conclusion:**
The primary rule is to **toggle the track between the inspection pair** (add if indirect/disconnected, remove if direct). However, exceptions exist (e.g., steps 1, 4, 6), requiring further evidence to refine the skill.
