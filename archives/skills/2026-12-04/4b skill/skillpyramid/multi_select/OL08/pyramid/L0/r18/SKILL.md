---
name: multi-select-ol08-r18
description: |
  **Provisional Skill: Onboarding Letter Sections Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Sections Based on Work Order Flags**  

**Supported Rules:**  
1. **`section a` (Position/Start Date):** Always required. The position ("Office Coordinator") and start date ("2027-08-09") are explicitly provided in the work order and are universally necessary for onboarding.  
2. **`section b` (Contact Info):** Always required. The contact name ("Alex Reed") and email ("alex.reed@example.org") are mandatory for communication and are not contingent on any flags.  
3. **`section d` (Handover):** Required when `company_equipment` is true. The handover method ("desk pickup") and date ("2027-08-06") are included because the company issues equipment (`company_equipment: true`).  
4. **`section e` (Relocation):** Required when `support_requested` is true. The relocation contact ("Pat North") and deadline ("2027-08-16") are included despite `cross_city_move: false`, as the employee requested relocation support.  
5. **`section f` (Access Slot):** Required when `normally_remote` is true. The access slot ("2027-08-09 09:30 UTC") aligns with the employee’s remote work status.  

**Unresolved Alternative:**  
- **`section c` (Training):** The training session ("TR-8390") and date ("2027-08-10") are not included in the final draft, despite `cohort_training: false`. This could reflect a policy that excludes training sections when cohort training is not required, but the evidence does not definitively rule out alternative explanations (e.g., training is optional but not required).  

**Evidence Cited:**  
- **Included Sections:** Trajectory `R18` includes `a`, `b`, `d`, `e`, `f` with correct field values, confirming their necessity.  
- **Excluded Sections:** `c` (training) is omitted, aligning with `cohort_training: false`, but `section g` (e.g., benefit info) is not included, even though `benefit_name` is provided in the reference. This suggests that benefits are not required unless explicitly tied to flags (e.g., `support_requested`).  

**Conclusion:**  
The final letter includes sections based on explicit flags (`company_equipment`, `support_requested`, `normally_remote`) and universal requirements (`a`, `b`). The inclusion of `e` despite `cross_city_move: false` is supported by `support_requested: true`, but the exclusion of `c` and `g` remains untested.
