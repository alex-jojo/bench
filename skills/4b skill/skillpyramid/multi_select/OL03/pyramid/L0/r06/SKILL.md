---
name: multi-select-ol03-r06
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Observed Rules for Section Inclusion**  
The trajectory confirms that **sections c (training), e (relocation), and f (access slot)** are required based on the employee’s attributes:  
- **cohort_training = true** → **section c** (training_session, training_date) is included.  
- **support_requested = true** → **section e** (relocation_contact, relocation_deadline) is included.  
- **normally_remote = true** → **section f** (access_slot) is included.  

**Unresolved Alternatives**  
- **Section x (referral_code)** is included in the draft but not explicitly required by any attribute. The reference sheet lists it as a possible section, but the policy does not specify a rule linking it to the attributes. This suggests **section x may not be required** in this case, though its inclusion could be an untested possibility (e.g., a universal default).  

**Evidence-Ruled-Out Possibilities**  
- **Section d (handover_method, handover_date)** is included despite **cross_city_move = false**. While handover details might be relevant for relocation, the attributes do not explicitly mandate this section. This implies **section d is not required** by the policy, but its inclusion was not ruled out by the evidence.  

**Preserved Alternatives**  
- **Section a (position, start_date)** and **section b (contact_name, contact_email)** are always required, as their fields align with general onboarding data regardless of attributes.  
- **Section x** may be required in other cases but is not triggered by the current attributes, leaving its inclusion as an unresolved alternative.  

**Key Takeaway**  
The policy requires sections tied to explicit attributes (e.g., training, relocation, remote access), but sections like **x** or **d** may be included based on untested assumptions, risking over-inclusion. Future tasks should prioritize attribute-based rules and validate non-essential sections.
