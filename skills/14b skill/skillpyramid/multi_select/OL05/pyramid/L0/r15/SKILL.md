---
name: multi-select-ol05-r15
description: |
  Provisional Skill: Section Inclusion Based on Attributes and Uniqueness
---

### Provisional Skill: Section Inclusion Based on Attributes and Uniqueness

**Supported Rules:**  
- **Section 'a' (Position/Start Date):** Always required, as it was included in the draft and no evidence suggests exclusion under any flag combination.  
- **Section 'b' (Contact Info):** Always required, as it was included and no flags indicate conditional exclusion.  
- **Section 'e' (Relocation Details):** Required when `cross_city_move` is true **and** `support_requested` is true (both true in this case).  
- **Section 'f' (Access Slot):** Required when a `handover_method` is specified (e.g., "desk pickup" in the reference data).  

**Unresolved Alternatives:**  
- The policy does not clarify whether `normally_remote` affects section inclusion (e.g., whether it excludes equipment-related sections).  
- No evidence confirms whether `company_equipment` being false excludes sections about equipment provision.  

**Exclusions from Evidence:**  
- **Duplicate sections** (e.g., writing section 'a' twice) are invalid and result in failure, even if all fields are correct. The draft in **R15** failed due to a duplicate 'a' despite correct field values.  
- **Unneeded sections** (e.g., sections not tied to the flags or reference data) are not tested here but would likely be ruled out by the policy.  

**Citations:**  
- Trajectory **R15** shows that sections 'a', 'b', 'e', and 'f' were appended, but the duplicate 'a' caused `task_success` to fail.  
- The `cross_city_move` and `support_requested` flags (both true) correlate with the inclusion of section 'e'.  
- The `handover_method` field in the reference data (non-null) correlates with the inclusion of section 'f'.  

**Applicability:**  
This skill applies to instances where flags and reference data align with the observed section requirements. Future tasks must ensure **no duplicates** and validate section inclusion against the five attributes.
