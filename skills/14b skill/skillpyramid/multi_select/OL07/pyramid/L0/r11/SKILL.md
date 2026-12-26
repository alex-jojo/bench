---
name: multi-select-ol07-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cohort_training` is true, include **Training schedule (c)**. When `support_requested` is true, include **Relocation support (e)**. When `normally_remote` is true, include **Remote access (f)**. Exclude **Equipment handover (d)** if `company_equipment` is false. Do not assume sections like `Referral award (x)` or `Anniversary benefit (y)` are required unless explicitly stated.

**Evidence:**  
- Trajectory **R11** shows the agent added **e** (Relocation support) and **f** (Remote access) correctly due to `support_requested` and `normally_remote` being true.  
- **c** (Training schedule) was omitted despite `cohort_training` being true, leading to task failure.  
- **d** (Equipment handover) was incorrectly added, violating the policy to exclude it when `company_equipment` is false.  
- **x** and **y** were added without evidence, demonstrating the need to avoid untested sections.  

**Unresolved Alternatives:**  
- The inclusion of **a** (Appointment) may depend on implicit requirements (e.g., preparing a welcome letter), but this is not explicitly tied to any fact.  
- The policy’s exact criteria for **a** or **b** remain ambiguous.  

**Conclusion:**  
Prioritize sections explicitly tied to the five defined facts. Avoid untested sections (e.g., **x**, **y**) and ensure required sections (e.g., **c**) are included when conditions are met.
