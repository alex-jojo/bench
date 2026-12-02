---
name: multi-select-ol11-r04
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes  
**Supported Rules**:  
- **Section 'a' (Position & Start Date)**: Always required.  
- **Section 'b' (Contact Info)**: Required if `cross_city_move` is true (confirmed by inclusion in this case).  
- **Section 'd' (Handover Details)**: Required if `cross_city_move` is true (confirmed by inclusion).  
- **Section 'e' (Relocation Info)**: Required if `cross_city_move` is true (confirmed by inclusion).  
- **Section 'f' (Access Slot)**: **Not required** when `normally_remote` is false (ruled out by this case; incorrect inclusion led to failure).  

**Unresolved Alternatives**:  
- Could `support_requested` or `company_equipment` affect section inclusion? No evidence in this case.  
- Could `cohort_training` influence sections? No direct link in this instance.  

**Evidence**:  
- Trajectory R04 includes sections a, b, d, e (correctly), but section f (access slot) was added with an incorrect date (`2028-07-17` instead of `2027-12-06`). This error invalidates the draft.  
- Since `normally_remote` is false, section f’s fields (e.g., `access_slot`) are **not required**. The incorrect value in this case confirms that section f should be excluded.  

**Key Takeaway**:  
When `normally_remote` is false, section f is **not required**. Including it with incorrect data (as in R04) results in a failed draft. This does not establish an absolute "never" rule but highlights the necessity of aligning field values with the correct attributes.
