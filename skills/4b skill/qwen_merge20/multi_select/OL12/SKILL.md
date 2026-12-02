

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Initialize** an empty draft.
2. **Evaluate** the work order attributes and reference data to determine which sections are required.
3. **Write** each required section using the correct fields from the work order.
4. **Submit** the draft only when it contains exactly one copy of every required section with all fields correct.

## Conditional Rules

### Always Required Sections
- **Section `a` (position/start_date)**: Always included.
- **Section `b` (contact_name/contact_email)**: Always included.

### Section Inclusion Based on Attributes
- **Section `c` (training_session/training_date)**: Included if `cohort_training` is true.  
  - **Excluded** if `cohort_training` is false, even if `support_requested` is true.  
  - **Unresolved**: If `support_requested` is true and `cohort_training` is false, is `c` required?  

- **Section `d` (handover_method/handover_date)**: Included if `cross_city_move` is true.  
  - **Excluded** if `cross_city_move` is false, even if `support_requested` is true.  
  - **Unresolved**: If `cross_city_move` is false but `support_requested` is true, is `d` required?  

- **Section `e` (relocation_contact/relocation_deadline)**: Included if `support_requested` is true **and** `cross_city_move` is true.  
  - **Excluded** if `support_requested` is false, even if `cross_city_move` is true.  
  - **Unresolved**: If `support_requested` is true but `cross_city_move` is false, is `e` required?  

- **Section `f` (access_slot)**: Included if `normally_remote` is true.  
  - **Excluded** if `normally_remote` is false, even if `company_equipment` is true.  
  - **Unresolved**: If `normally_remote` is true but `company_equipment` is false, is `f` required?  

- **Section `x` (referral_code)**: Included if `normally_remote` is true or `support_requested` is true.  
  - **Unresolved**: No clear attribute ties `x` to inclusion. May require further testing.  

### Excluded Sections
- **Section `c`**: Excluded if `cohort_training` is false, even if `support_requested` is true.  
- **Section `d`**: Excluded if `cross_city_move` is false, even if `support_requested` is true.  
- **Section `e`**: Excluded if `support_requested` is false, even if `cross_city_move` is true.  
- **Section `f`**: Excluded if `normally_remote` is false, even if `company_equipment` is true.  
- **Section `x`**: Excluded if no attribute explicitly ties it to inclusion.  

## Unresolved Cases
1. **Section `c`**: If `support_requested` is true and `cohort_training` is false, is training required?  
2. **Section `d`**: If `cross_city_move` is false but `support_requested` is true, is handover required?  
3. **Section `e`**: If `support_requested` is true but `cross_city_move` is false, is relocation required?  
4. **Section `f`**: If `normally_remote` is true but `company_equipment` is false, is access slot required?  
5. **Section `x`**: If no attribute explicitly ties it to inclusion, is referral code required?  

## Policy Notes
- **Sections are included** if their fields align with the work order’s attributes.  
- **Sections are excluded** if their fields are not explicitly required by the attributes.  
- **Field values** must match the reference data exactly. A correct section is only rewarded if all fields are correct.  
- **Duplicate or missing sections** result in zero credit.  
- **Failed submissions** are treated as evidence against the observed case only.  

## Example Workflow
1. **Check attributes**:  
   - `cohort_training: true` → Include section `c`.  
   - `cross_city_move: true` → Include section `d`.  
   - `support_requested: true` → Include section `e`.  
   - `normally_remote: true` → Include section `f`.  
2. **Write sections**:  
   - `write_section("a", {position: "Manager", start_date: "2023-10-01"})`  
   - `write_section("b", {contact_name: "John Doe", contact_email: "john@example.com"})`  
   - `write_section("c", {training_session: "2023-10-05", training_date: "2023-10-05"})`  
   - `write_section("d", {handover_method: "Courier", handover_date: "2023-10-03"})`  
   - `write_section("e", {relocation_contact: "Jane Smith", relocation_deadline: "2023-10-10"})`  
   - `write_section("f", {access_slot: "2023-10-04 10:00 UTC"})`  
3. **Submit** when all sections are included with correct fields.  
```