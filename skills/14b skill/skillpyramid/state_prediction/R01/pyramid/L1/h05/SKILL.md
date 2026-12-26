---
name: state-prediction-r01-h05
description: |
  Provisional Skill with Track Toggle Reuse
---

### Provisional Skill

**Rules Derived from Trajectory H05:**

1. **K1 (AB):**
   - **Direct Relationship (AB exists):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track]
   - **Disconnected Relationship (no path between A and B):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track]
   - **Indirect Relationship (A-B connected via other stations):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

2. **K2 (CD):**
   - **Direct Relationship (CD exists):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track]
   - **Disconnected Relationship (no path between C and D):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track]
   - **Indirect Relationship (C-D connected via other stations):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

3. **K3 (BE):**
   - **Direct Relationship (BE exists):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track]
   - **Disconnected Relationship (no path between B and E):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track]
   - **Indirect Relationship (B-E connected via other stations):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

**Applicability & Unresolved Cases:**
- Direct and disconnected relationship handling is now standardized via the `track-toggle-based-on-relationship` skill.
- Indirect relationship handling remains delegated to `indirect-path-modification`, with ambiguity in target track selection persisting as noted in original trajectory data.

**Citations:**
- Trajectory H05: Steps 1–8 demonstrate the above rules, with K1’s indirect action (removing CD) and K3’s indirect action (removing DE/BE) being key unresolved cases.
