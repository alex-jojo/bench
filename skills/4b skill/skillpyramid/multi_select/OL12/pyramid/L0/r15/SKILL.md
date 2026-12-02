---
name: multi-select-ol12-r15
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  

**Supported Rules:**  
1. **Cohort Training Required:** When `cohort_training` is true, **section a** (position and start date) is included.  
   - **Evidence:** The work order has `cohort_training: true`, and section a is included in the final draft.  

2. **Relocation Support Required:** When `support_requested` is true, **section e** (relocation contact and deadline) is included.  
   - **Evidence:** The work order has `support_requested: true`, and section e is included in the final draft.  

3. **On-Site Work Required:** When `normally_remote` is false, **section f** (access slot) is included.  
   - **Evidence:** The work order has `normally_remote: false`, and section f is included in the final draft.  

4. **Contact Information Always Required:** **Section b** (contact name and email) is always included.  
   - **Evidence:** Section b is present in the final draft regardless of other flags.  

**Unresolved Alternatives:**  
- **Access Slot for Remote Workers:** The policy does not specify whether **section f** (access slot) is required when `normally_remote` is true. This remains untested.  
  - **Ruled Out:** In this case, `normally_remote: false` and section f is included, but this does not confirm a general rule for remote workers.  

- **Training Details in Section a:** The reference includes `training_session` and `training_date`, but these are not included in the final draft. This may indicate that training details are not required in section a, though the policy does not explicitly address this.  

**Alternative Explanations:**  
- **Section e (Relocation):** The inclusion of section e may depend on `support_requested` and `cross_city_move`, but `cross_city_move: false` does not preclude its inclusion.  
- **Section f (Access Slot):** The requirement for an access slot could be tied to on-site work (`normally_remote: false`), but this is not explicitly stated in the policy.  

**Trajectory Cited:**  
- **Episode R15:** The final draft includes sections a, b, e, f, aligning with the supported rules. The task success confirms correctness.  

**Conclusion:** The onboarding letter includes sections based on explicit flags (`cohort_training`, `support_requested`, `normally_remote`) and always-required data (contact info). Unresolved cases involve assumptions about remote access slots and training details.
