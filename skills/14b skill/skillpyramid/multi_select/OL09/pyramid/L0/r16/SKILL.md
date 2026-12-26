---
name: multi-select-ol09-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include "e" (Relocation support)** when `support_requested` is true.  
- **Exclude "d" (Equipment handover)** when `company_equipment` is false.  
- **Avoid "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly tied to the employee’s tenure or referral status (not evident here).  

**Observations:**  
- The trajectory added "x" and "y" (rewarded with +1 each), but these sections were **untested** and **not required** by the facts (no mention of referrals or anniversaries).  
- "e" (Relocation support) was **excluded**, but `support_requested` is true, which **rules out** its omission. The task failed, indicating "e" was missing.  
- "d" (Equipment handover) was added but `company_equipment` is false, making it **untested** (though likely incorrect).  

**Unresolved Alternatives:**  
- "c" (Training schedule) was added but `cohort_training` is true. Its inclusion might be valid, but the reward was 0, suggesting ambiguity.  
- "a" (Appointment) was rewarded, but its necessity is unclear without explicit policy linkage.  

**Evidence:**  
- Trajectory IDs: `R16` (task failed with draft: ["a", "c", "d", "x", "y"]).  
- `support_requested` = true → "e" must be included (excluded in this case).  
- `company_equipment` = false → "d" should be excluded (included here).  

**Conclusion:**  
Future tasks must prioritize "e" when relocation support is requested, avoid "d" without equipment issuance, and defer "x"/"y" to cases with explicit referral/tenure triggers.
