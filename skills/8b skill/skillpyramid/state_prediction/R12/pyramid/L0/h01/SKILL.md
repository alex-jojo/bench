---
name: state-prediction-r12-h01
description: |
  Skill: Button Effect and Pre-Press Relationship Classification
---

```markdown
## Skill: Button Effect and Pre-Press Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles the presence of track AB. If AB is absent, it adds AB; if present, it removes AB.
- **K2 (CD):** Toggles the presence of track CD. If CD is absent, it adds CD; if present, it removes CD.
- **K3 (BE):** Toggles the presence of track BE. If BE is absent, it adds BE; if present, it removes BE.

**Applicability:**
- The same button and relationship always select the same edit (toggle the inspection pair track).
- The pre-press relationship of the inspection pair is determined by the current presence of the track:
  - **Direct:** Track exists (e.g., AB is present).
  - **Indirect:** Stations are connected via other tracks (e.g., A and B connected through E).
  - **Disconnected:** No track exists and no indirect path (e.g., C and D before CD is added).

**Unresolved Cases:**
- **Ambiguity in Track Addition/Removal:** In trajectory H01, pressing K1 (AB) in step 2 added AE instead of AB, contradicting the toggle rule. This suggests alternative effects (e.g., adding a connected track) may exist, but the evidence rules out this possibility for the given instance.
- **Indirect Connections:** The classification of indirect paths depends on the current track set, which may vary across states.

**Observations from Trajectory H01:**
- **Step 1 (K2/CD):** Pre-press relationship: disconnected (CD absent). Edit: added CD.
- **Step 2 (K1/AB):** Pre-press relationship: disconnected (AB absent). Edit: added AB.
- **Step 5 (K1/AB):** Pre-press relationship: indirect (A-B via E). Edit: added AB.
- **Step 7 (K2/CD):** Pre-press relationship: indirect (C-D via A). Edit: added CD.

**Conclusion:**
The skill assumes the inspection pair track is toggled by the button press. Pre-press relationships are classified based on track presence and connectivity, with indirect paths determined by existing tracks. The trajectory evidence supports this rule but leaves room for alternative interpretations in ambiguous cases.
```
