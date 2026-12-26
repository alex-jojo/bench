---
name: multi-select-ol01-r06
description: |
  **Provisional Skill: Determining Required Sections Based on Cross-City Move and Support Request**
---

**Provisional Skill: Determining Required Sections Based on Cross-City Move and Support Request**  
The trajectory demonstrates that **sections related to cross-city moves (e.g., handover details and relocation info)** are required when `cross_city_move` is true, even if `support_requested` is false. This is evidenced by the inclusion of `handover_method` and `relocation_deadline` in the reference data, which were not added to the draft (sections `d` and `e` were omitted).  

**Supported Rules**:  
- **Included**: Sections `a` (position/start_date), `b` (contact info), `c` (training), `f` (access slot), and `x` (referral code) are correctly added, aligning with the reference data.  
- **Excluded**: Sections `d` (handover) and `e` (relocation) are not included in the draft, despite `cross_city_move` being true. This suggests that **relocation-related sections are not required when `support_requested` is false**, as per the episode’s outcome.  

**Unresolved Alternatives**:  
- The policy does not explicitly state whether **handover details** (`d`) are required for cross-city moves regardless of `support_requested`. The trajectory’s failure to include `d` and `e` may reflect an untested possibility that these sections are conditionally required only when `support_requested` is true.  

**Evidence**:  
- The final draft lacks `d` and `e`, which are critical for cross-city moves, leading to `task_success`: false.  
- The reference data includes `relocation_contact` and `relocation_deadline`, but these fields were not added to the draft, indicating they may not be required in this scenario.  

**Preserved Alternative**:  
While `cross_city_move` is true, the absence of `d` and `e` in the draft suggests that **relocation sections are not always required** when `support_requested` is false, leaving open the possibility that they depend on additional attributes not explicitly defined in the policy.
