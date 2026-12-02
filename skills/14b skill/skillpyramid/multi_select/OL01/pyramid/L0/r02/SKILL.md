---
name: multi-select-ol01-r02
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Always Required Sections:**
   - **Section `a`** (position, start_date): Included in all cases. Observed in successful steps (R02: steps 1, 2, 3).
   - **Section `b`** (contact_name, contact_email): Always required. Observed in successful steps (R02: steps 1, 2, 3).

2. **Conditionally Required Sections:**
   - **Section `f`** (access_slot): Required when `normally_remote` is true. Observed in R02 (step 3) where `normally_remote` was true, and the section was correctly included with reward=1.
   - **Section `x`** (referral_code): **Excluded** in this case. The draft included it (R02: step 4), but it earned reward=0, indicating it was unnecessary. No policy rule links `referral_code` to the observed flags.

3. **Unresolved Cases:**
   - **Cross-city relocation (`cross_city_move`=true):** No sections explicitly tied to this flag were included in the draft (e.g., relocation_contact, handover_method). Whether these require separate sections remains untested.
   - **Training/session details:** `training_session` and `training_date` were not included in any section. Their required status is unresolved.

**Excluded Possibilities:**
- Section `x` (referral_code) is **not required** when `support_requested` is false (as in R02). The draft’s inclusion of this section caused a reward=0, confirming it was incorrect.

**Alternative Explanations:**
- The failure in R02 may stem from missing sections tied to `cross_city_move` (e.g., relocation details), but this remains untested. The current evidence does not rule out such sections.
