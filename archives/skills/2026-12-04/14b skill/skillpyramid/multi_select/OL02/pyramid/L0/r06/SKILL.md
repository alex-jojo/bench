---
name: multi-select-ol02-r06
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observations from Trajectory R06:**  
- Sections **a**, **b**, and **f** were included in the successful draft.  
  - **Section a** (position, start_date) and **section b** (contact details) were written with values from the reference data.  
  - **Section f** (access_slot) was included despite no explicit flag linking it to the attributes (e.g., `normally_remote` is true, but this is not directly tied to `access_slot`).  

**Established Rules (from this instance):**  
- **Sections a and b** are required when their fields (`position`, `start_date`, `contact_name`, `contact_email`) are present in the reference data.  
- **Section f** is required when the reference data includes an `access_slot` field, regardless of flag values (e.g., `normally_remote` or `handover_method`).  

**Untested Possibilities:**  
- Whether other sections (e.g., relocation support, training details) are excluded due to flags like `cross_city_move` (false) or `support_requested` (true).  
- Whether `normally_remote` (true) triggers additional sections (e.g., remote work setup instructions).  

**Evidence-Ruled-Out Cases:**  
- **Sections unrelated to reference fields** (e.g., `relocation_contact`, `referral_code`) were not included, suggesting they are not required by this policy unless explicitly tied to attributes.  

**Limitations:**  
- This single example cannot confirm **always/never** rules. For instance, `access_slot` might be required only when `handover_method` is "desk pickup" (not tested here).  
- Alternative explanations: The inclusion of sections may depend on **reference data completeness**, not just flags.  

**Actionable Rule (Provisional):**  
Include sections **a**, **b**, and **f** when their respective fields are present in the reference data. Avoid sections without corresponding reference fields unless attributes explicitly require them. Further episodes are needed to validate flag-based triggers.  

---  
**Cited Trajectory:** R06 (task_success: true, sections a, b, f included).
