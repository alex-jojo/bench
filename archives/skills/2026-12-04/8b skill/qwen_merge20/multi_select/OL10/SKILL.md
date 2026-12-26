

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. Start with an empty draft.
2. Use `write_section` to append required sections in any order.
3. Submit exactly once when all required sections are correctly included.
4. Avoid duplicates; each section must appear only once.

## Conditional Rules
- **Always Required:**  
  - Include **section a (Position/Start Date)** and **section b (Contact Name/Email)** regardless of attributes.  
  - These sections are foundational and must be included in all valid drafts.

- **Attribute-Driven Inclusions:**  
  - **Section c (Training Session/Date):** Required if `cohort_training` is **true**.  
  - **Section d (Handover Method/Date):** Required if `company_equipment` is **true**.  
  - **Section e (Relocation Contact/Deadline):** Required if **either** `cross_city_move` or `support_requested` is **true**.  
  - **Section f (Access Slot):** Required if `normally_remote` is **true**.  

- **Excluded Sections:**  
  - **Section x (Referral Code):** Not required if `cross_city_move` is **false** and `support_requested` is **false**.  
  - **Section g (Benefit Name):** Not required in this context (no attribute triggers its inclusion).  

- **Duplicate Handling:**  
  - Duplicates of any section invalidate the draft. Only the first valid write earns a reward; subsequent writes to the same section are ignored.

## Unresolved Cases
- **Section d (Handover):**  
  - Unclear if `support_requested` alone triggers section d when `cross_city_move` is false. Evidence from R03 and R04 suggests it may depend on both flags.  

- **Section e (Relocation):**  
  - Ambiguity remains about whether `support_requested` alone (without `cross_city_move`) requires section e. R01 and R14 suggest it may not.  

- **Section c (Training):**  
  - No evidence confirms if `cohort_training` triggers section c when `support_requested` is false. R19 indicates omission of section c may be valid in some cases.  

- **Section f (Access Slot):**  
  - No evidence rules out additional dependencies (e.g., `company_equipment` or `support_requested`) for section f.  

## Policy Constraints
- Sections are required based on **at most two attributes**.  
- The reference includes sections not written in the draft, indicating their conditions were unmet.  
- A failed submission does not confirm a rule is incorrect; it only indicates missing or incorrect fields.  

## Final Notes
- Always verify attribute combinations (e.g., `cross_city_move` + `support_requested`) for sections like e.  
- Avoid including sections not mandated by the observed flags.  
- Duplicates are strictly prohibited, even if fields are correct.  
```