---
name: multi-select-ol08-r04
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Established Rules:**
- **Relocation support (e)** is required when `support_requested` is **true**.  
  *Evidence:* In this case, the employee explicitly requested relocation support (`support_requested = true`), and section `e` was added and rewarded.

**Untested Possibilities:**
- **Equipment handover (d)** was added despite `company_equipment = false`. The policy may require this section regardless of equipment issuance, or it may depend on other factors (e.g., `normally_remote` or `cross_city_move`).  
  *Observation:* The reward for adding `d` was granted, but no explicit rule links `d` to `company_equipment = false`. This remains untested without further data.

**Excluded Possibilities:**
- **Training schedule (c)** was not added, though `cohort_training = true`. The policy does not mandate `c` for cohort training.  
  *Evidence:* The draft included `a` (Appointment) instead of `c`, and the task succeeded without `c`. This rules out a direct dependency between `cohort_training` and `c`.

**Alternative Explanations:**
- **Appointment (a)** and **Remote access (f)** may be required by default or tied to other unobserved facts (e.g., `normally_remote` or general onboarding mandates). Their inclusion here does not conflict with the given facts but cannot be confirmed as universally applicable.  

**Trajectory Citations:**  
- `R04` (steps 1–4): `e` was added for `support_requested = true`; `d` was added despite `company_equipment = false`; `c` was omitted despite `cohort_training = true`.  

**Note:** A single example cannot establish universal rules. Future cases must validate dependencies for `a`, `d`, and `f`.
