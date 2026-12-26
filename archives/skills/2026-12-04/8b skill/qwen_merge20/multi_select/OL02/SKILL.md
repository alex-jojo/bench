

# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Initialize Draft**: Start with an empty draft.
2. **Evaluate Attributes**: Check the values of `cross_city_move`, `support_requested`, `normally_remote`, `cohort_training`, and `company_equipment`.
3. **Write Required Sections**: Use `write_section` for each required section, ensuring all fields match the reference data exactly.
4. **Avoid Duplicates**: Do not write any section more than once (duplicates earn 0 reward).
5. **Submit**: Call `submit()` only when all required sections are included with correct fields.

## Conditional Rules
- **Always Required**:  
  - **Section `a` (Position/Start Date)**: Mandatory regardless of attributes.  
  - **Section `b` (Contact Name/Email)**: Mandatory regardless of attributes.  

- **Conditional Inclusion**:  
  - **Section `d` (Handover Details)**: Required if `cross_city_move` is true.  
  - **Section `e` (Relocation Support)**: Required if both `cross_city_move` and `support_requested` are true.  
  - **Section `f` (Access Slot)**: Required if `normally_remote` is true.  
  - **Section `c` (Training Details)**: Required if `cohort_training` is true.  
  - **Section `y` (Benefit Name)**: Not required if `cross_city_move` is false and `support_requested` is true (evidence from R05).  

- **Field Value Precision**:  
  - All fields must match the reference data exactly. Incorrect values (e.g., `access_slot` in R20) result in 0 reward, even if the section is included.  

## Unresolved Cases
1. **Section `y` (Benefit Name)**:  
   - May depend on untested conditions (e.g., `company_equipment` or `normally_remote`).  
   - Policy ambiguity: Could be required under other attribute combinations (e.g., `support_requested` = true).  

2. **Section `d` (Handover Details)**:  
   - May require additional conditions (e.g., `company_equipment` = true) in some cases, but evidence from R07 rules out this dependency.  

3. **Section `c` (Training Details)**:  
   - May require `support_requested` = true in addition to `cohort_training` = true, but this is untested.  

4. **Section `e` (Relocation Support)**:  
   - Could be required if `cross_city_move` is true alone, but evidence from R16 rules this out.  

## Key Constraints
- **No Edits**: Once a section is written, it cannot be modified or removed.  
- **Single Instance**: Each section must be written exactly once. Duplicates invalidate the draft.  
- **Submission Finality**: `submit()` must be called only after all required sections are correctly included.  

## Example Workflow
1. If `cross_city_move` = true and `support_requested` = true:  
   - Include sections `a`, `b`, `d`, `e`.  
2. If `normally_remote` = true:  
   - Include section `f`.  
3. If `cohort_training` = true:  
   - Include section `c`.  
4. Avoid section `y` if `cross_city_move` = false and `support_requested` = true.  

## Notes
- A failed submission in one episode does not invalidate rules for other cases.  
- Always verify field values against the reference data to avoid reward 0.  
- Unresolved cases (e.g., section `y`) should be handled with caution, prioritizing confirmed rules.  

---  
This skill synthesizes all supported rules, resolves conflicts via attribute conditions, and explicitly notes unresolved ambiguities.