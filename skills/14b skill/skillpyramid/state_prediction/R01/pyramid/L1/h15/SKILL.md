---
name: state-prediction-r01-h15
description: |
  Provisional Skill for Button Actions with Reuse
---

### Provisional Skill for Button Actions with Reuse

**Supported Rules:**
- **Direct Relationship:** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track]
- **Disconnected Relationship:** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track]
- **Indirect Relationship:** [reuse skill: track-toggle-based-on-relationship | when: indirect relationship | provides: modify indirect path]

**Conclusion:**
- Direct and disconnected relationship handling is fully delegated to the [reuse skill: track-toggle-based-on-relationship] atomic capability. Indirect cases also use the same skill for consistent path modification. 

**Trajectory IDs:** H15 (steps 1–4 confirm delegation to shared atomic capability; steps 5–7 use indirect path modification via reuse).
