---
name: multi-select-ol07-r19
description: |
  Provisional Skill: Section Inclusion Based on Flags
---

### Provisional Skill: Section Inclusion Based on Flags

**Observations from Trajectory R19:**
- The draft included sections a–f, but the task failed (`task_success: false`), indicating missing or incorrect sections.
- The work order flags: `cross_city_move: true`, `company_equipment: true`, `cohort_training: true`, `support_requested: false`, `normally_remote: true`.
- Sections like `e` (relocation details) and `c` (training) were added, but the final draft lacked sections required by the policy (e.g., equipment issuance, remote setup, or benefit allocation).

**Supported Rules:**
1. **`cross_city_move: true`** → Requires a relocation section (e.g., section e). ✅ Included.
2. **`company_equipment: true`** → Requires an equipment issuance section (untested; not in draft). ❓ Missing.
3. **`cohort_training: true`** → Requires training details (section c). ✅ Included.
4. **`normally_remote: true`** → May require a remote setup section (untested; not in draft). ❓ Missing.
5. **`support_requested: false`** → Excludes relocation support sections (e.g., section f). ✅ Correctly excluded.

**Unresolved Alternatives:**
- The policy may require **additional sections** (e.g., benefit allocation, remote setup) based on `normally_remote` or `company_equipment`, but these were not tested in this episode.
- The duplicate section `a` was rejected (`reward: 0`), confirming that **duplicates do not count** toward task success.

**Conclusion:**
Include sections explicitly tied to flags (`cross_city_move`, `cohort_training`), but verify if `company_equipment` and `normally_remote` require additional sections not tested here. Avoid duplicates.  
**Evidence:** Trajectory R19 (missing sections, duplicate penalty).
