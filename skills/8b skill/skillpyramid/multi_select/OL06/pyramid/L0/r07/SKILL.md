---
name: multi-select-ol06-r07
description: |
  **Skill:**
---

**Skill:**  
Based on the trajectory, the supported rules are:  
- **"e" (Relocation support)** is required when `support_requested` is true (observed in the initial request).  
- **"d" (Equipment handover)** is required when `company_equipment` is true.  
- **"c" (Training schedule)** is **not** required when `cohort_training` is false (explicitly stated in the initial request).  
- **"f" (Remote access)** is **not** required when `normally_remote` is false (employee works on-site).  

**Unresolved alternatives:**  
- **"y" (Anniversary benefit)** was included despite no evidence linking it to the facts. Its inclusion remains unexplained.  
- **"a" (Appointment)** and **"b" (Onboarding contact)** are likely always required, but the policy does not explicitly state this, leaving their necessity as a default assumption.  

**Evidence:**  
- `support_requested` is true → "e" was **omitted** in the final draft, leading to task failure.  
- `cohort_training` is false → "c" was **incorrectly added**.  
- `company_equipment` is true → "d" was correctly added.  
- `normally_remote` is false → "f" was **incorrectly added**.  

**Trajectory IDs:**  
- Step 1–6: Added "a", "b", "d", "c", "f", "y" (incorrectly).  
- Step 7: Submitted with missing "e" and including "y", "c", "f".  
- Outcome: Task failed due to missing "e" and extraneous sections.  

This example illustrates that while some sections depend on specific facts (e.g., "e" on `support_requested`), others (e.g., "a", "b") may be assumed mandatory, but their policy basis remains unclear.
