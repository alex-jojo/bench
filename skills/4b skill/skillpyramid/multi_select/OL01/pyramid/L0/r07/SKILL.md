---
name: multi-select-ol01-r07
description: |
  **Provisional Skill: Determining Required Sections Based on Flags**
---

**Provisional Skill: Determining Required Sections Based on Flags**  
The observations establish that specific sections are included in the onboarding letter based on the employee’s attributes:  
- **`cohort_training` (true)** → Section **`c`** (training details) is required.  
- **`cross_city_move` (true)** and **`support_requested` (true)** → Section **`e`** (relocation details) is required.  
- **`normally_remote` (true)** → Section **`f`** (access slot) is required.  
- **`position`** and **`start_date`** (always present in the reference) → Section **`a`** is always included.  
- **`contact_name`** and **`contact_email`** (always present in the reference) → Section **`b`** is always included.  

**Rules Established**:  
- Sections **`a`**, **`b`**, **`c`**, **`e`**, and **`f`** are required when their corresponding flags are true or when fields are explicitly provided in the reference.  
- Sections not included (e.g., `d`, `g`, etc.) are **not required** in this case, as their attributes (e.g., `company_equipment` is false) do not trigger inclusion.  

**Untested Possibility**:  
- Whether **`company_equipment`** (false) would require a section related to equipment (e.g., section `d`) if it were true. This remains untested and is not ruled out by the evidence.  

**Alternative Explanations**:  
- Sections **`a`** and **`b`** are always included, regardless of flags, as their fields are explicitly required by the reference.  
- The inclusion of **`e`** (relocation) is tied to both `cross_city_move` and `support_requested`, but no single flag alone guarantees its inclusion.  

**Conclusion**: The draft adheres to the policy by including sections based on explicit flags and reference fields, with no conflicting or redundant sections. Unresolved alternatives involve potential dependencies on untested flags (e.g., `company_equipment`).
