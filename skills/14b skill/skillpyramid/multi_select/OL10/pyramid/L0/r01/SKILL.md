---
name: multi-select-ol10-r01
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is true, the required sections include **Appointment (a)**, **Equipment handover (d)**, **Anniversary benefit (y)**, and **Referral award (x)**. This applies regardless of `support_requested`, `company_equipment`, or `normally_remote` status in this case.  

**Evidence for Inclusion:**  
- **Appointment (a):** The employee has a defined start date (2027-05-31), which likely triggers the need for scheduling formalities.  
- **Equipment handover (d):** Added despite `company_equipment` being false, suggesting this section may be required procedurally or for documentation even when equipment is not issued.  
- **Anniversary benefit (y):** Possibly tied to `cross_city_move` being true, though the direct link is untested.  
- **Referral award (x):** Included without explicit policy linkage to the facts, implying it may be a standard onboarding step.  

**Evidence for Exclusion:**  
- **Relocation support (e):** Excluded because `support_requested` is false. The policy likely rules out this section when no relocation support is requested.  

**Unresolved Alternatives:**  
- **Training schedule (c):** Not tested here; `cohort_training` is false, but the policy may require this section under other conditions.  
- **Remote access (f):** Not tested; `normally_remote` is true, but the connection to this section is unclear.  

**Cited Trajectory:**  
- Trajectory ID: `R01`  
- Observations: Sections `a`, `d`, `y`, and `x` were added and submitted successfully, confirming their inclusion under the given conditions.
