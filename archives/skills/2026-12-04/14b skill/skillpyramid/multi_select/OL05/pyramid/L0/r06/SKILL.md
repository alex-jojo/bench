---
name: multi-select-ol05-r06
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (Supported by Trajectory R06):**
- **Section a** (position/start date) is **always required**.  
  - *Evidence*: Included in the draft with reward=1, and no flag conditions contradict its necessity.
- **Section b** (contact details) is **always required**.  
  - *Evidence*: Included with reward=1, and no flag conditions suggest exclusion.
- **Section d** (handover method/date) is **required when `normally_remote` is true**.  
  - *Evidence*: `normally_remote` = true, and section d was included with reward=1.
- **Section e** (relocation contact/deadline) is **required when `cross_city_move` is true**.  
  - *Evidence*: `cross_city_move` = true, and section e was included with reward=1.
- **Section f** (access slot) is **required when `training_date` is specified**.  
  - *Evidence*: `training_date` = "2027-09-08" (in reference data), and section f was included with reward=1.

**Excluded Possibilities (Ruled Out by Trajectory R06):**
- **Section x** (referral code) is **not required when `support_requested` is true**.  
  - *Evidence*: `support_requested` = true, but section x was included with reward=0, indicating it was unnecessary here.

**Unresolved Alternatives (Not Determined by Trajectory R06):**
- **Sections for equipment** (e.g., `company_equipment` = true) or **training details** (e.g., `training_session` = "TR-8031") may be required, but their inclusion was **not tested** in this episode.  
  - *Observation*: The draft lacked sections addressing equipment or training specifics, but the task failed due to other errors (e.g., section x). These sections may be required under the policy but were not evaluated here.

**Conclusion:**  
Include sections a, b, d, e, and f based on the observed conditions. Exclude section x when `support_requested` is true. Further testing is needed to confirm requirements for equipment/training sections.
