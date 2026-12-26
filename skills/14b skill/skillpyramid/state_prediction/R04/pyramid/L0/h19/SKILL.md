---
name: state-prediction-r04-h19
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H19:**

1. **K1 (AB):**
   - **Direct Relationship (AB exists):** Add **CE** (goal track).
     - *Evidence:* Step 1: `before` includes AB → `after` adds CE.

2. **K2 (CD):**
   - **Indirect Relationship (C-D connected via others):** Remove **BD** (non-goal track).
     - *Evidence:* Step 2: C-D are connected via B-E → `after` removes BD.
   - **Disconnected Relationship (C-D not connected):** Add **CD** (goal track).
     - *Evidence:* Step 4: C-D are disconnected → `after` adds CD.
   - **Direct Relationship (CD exists):** Remove **AB** (non-goal track).
     - *Evidence:* Step 5: CD exists → `after` removes AB.

3. **K3 (BE):**
   - **Direct Relationship (BE exists):** Remove **BE** (non-goal track).
     - *Evidence:* Step 3: BE exists → `after` removes BE.
   - **Disconnected Relationship (BE not connected):** Add **DE** (goal track).
     - *Evidence:* Step 6: BE is disconnected → `after` adds DE.

**Unresolved Cases:**
- The rules for K2 (CD) assume the target tracks (BD, CD, AB) depend on the relationship and current state, but this pattern is untested in other contexts (e.g., K2 with indirect relationship in a different state may not remove BD).
- No evidence for K1 in non-direct relationships (e.g., indirect or disconnected AB).

**Applicability:**
- These rules apply to the observed trajectory H19. Other scenarios (e.g., K1 with indirect AB) are untested and may differ.
