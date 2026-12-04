---
name: multi-select-ol11-r08
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules (Evidence-Based):**  
1. **Section 'a' (Position & Start Date)** is required when the work order includes `position` and `start_date` fields.  
   - *Evidence*: Trajectory R08 included section 'a' with correct values for `position` ("Design Assistant") and `start_date` ("2027-06-14"). No conflicting cases observed.  

2. **Section 'b' (Contact Information)** is required when `contact_name` and `contact_email` are provided in the work order.  
   - *Evidence*: Trajectory R08 included section 'b' with correct values for `contact_name` ("Robin Hale") and `contact_email` ("robin.hale@example.org").  

3. **Section 'f' (Access Slot)** is required when `access_slot` is specified in the work order, regardless of `normally_remote` status.  
   - *Evidence*: Trajectory R08 included section 'f' with `access_slot` ("2027-06-14 11:00 UTC"). The employee was marked `normally_remote: true`, but this did not exclude the section.  

**Unresolved Alternatives (Not Ruled Out):**  
- **Sections not tested**: Other sections (e.g., relocation support, training details) were not included in R08. Their inclusion depends on untested attributes like `support_requested` (true in R08) or `training_session` (provided in reference data).  
- **Conditional dependencies**: The policy allows sections to depend on up to two attributes. For example, `cross_city_move` or `company_equipment` might influence sections not included here, but no evidence exists to confirm or refute this.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Sections unrelated to provided fields**: No evidence suggests sections requiring `relocation_contact` or `referral_code` (present in R08 reference) are required. These fields were not used in any written sections.  
- **Duplicates or incorrect fields**: Trajectory R08 succeeded with exactly one copy of each required section. Duplicates or incorrect fields (e.g., wrong `access_slot` value) would have failed, but no such cases were observed.  

**Limitations**:  
A single example (R08) cannot establish *always* or *never* rules. For instance, section 'f' might be conditionally required only when `normally_remote: true`, but this is unconfirmed. Further data is needed to validate these rules.
