

```markdown
# Onboarding Letter Section Inclusion Rules

## Application Procedure
1. Begin with an empty draft.
2. For each required section, use `write_section(section, fields)` with exact field values from the reference.
3. Ensure all required sections are included **exactly once** with correct fields.
4. Submit the draft when all required sections are included and fields are accurate.

## Conditional Rules
### Always Required
- **Section 'a' (Position & Start Date)**: Always included.  
  - Fields: `position`, `start_date`.
- **Section 'b' (Contact Info)**: Always included.  
  - Fields: `contact_name`, `contact_email`.

### Conditional Inclusion
- **Section 'c' (Training Details)**: Required if `cohort_training` is **true**.  
  - Fields: `training_session`, `training_date`.
- **Section 'd' (Handover Details)**: Required if `cross_city_move` is **true**.  
  - Fields: `handover_method`, `handover_date`.  
  - **Note**: Dependency on `company_equipment` is unresolved.
- **Section 'e' (Relocation Details)**: Required if `cross_city_move` is **true**.  
  - Fields: `relocation_contact`, `relocation_deadline`.  
  - **Note**: Role of `support_requested` is unresolved.
- **Section 'f' (Access Slot)**: Required if `normally_remote` is **true**.  
  - Fields: `access_slot`.

## Unresolved Cases
1. **Section 'd' (Handover Details)**:  
   - Conflicting evidence: Some sources suggest it depends on `company_equipment` being **true**, while others tie it to `cross_city_move` being **true**.  
   - **Resolution**: Current policy aligns with `cross_city_move` as the trigger, but `company_equipment`’s role remains untested.

2. **Section 'e' (Relocation Details)**:  
   - Conflicting evidence: Some sources require both `cross_city_move` and `support_requested` to be **true**, while others only require `cross_city_move`.  
   - **Resolution**: Current policy uses `cross_city_move` as the sole trigger, but `support_requested`’s influence is unresolved.

3. **Section 'f' (Access Slot)**:  
   - Conflicting evidence: Some sources suggest it is required when `normally_remote` is **false**, while others tie it to `normally_remote` being **true**.  
   - **Resolution**: Current policy uses `normally_remote` being **true** as the trigger, but `normally_remote` being **false** may require further testing.

## Key Constraints
- **Exact Field Values**: Fields must match the reference exactly. Incorrect values (e.g., `2028-07-17` instead of `2027-10-04`) invalidate the section, even if included.  
- **No Duplicates**: Duplicates of any section (e.g., section 'a') are invalid and earn zero credit.  
- **Attribute Limits**: Sections are required based on **at most two attributes**. Untested combinations (e.g., `company_equipment` + `cross_city_move`) may require further validation.

## Resolved Exclusions
- **Section 'd'**: Excluded when `cross_city_move` is **false** (confirmed in R04).  
- **Section 'c'**: Excluded when `cohort_training` is **false** (confirmed in R01).  
- **Section 'e'**: Excluded when `cross_city_move` is **false** (confirmed in R03).  
- **Section 'f'**: Excluded when `normally_remote` is **false** (confirmed in R04).

## Final Notes
- **Task Success**: Achieved only when all required sections are included with correct fields.  
- **Unneeded Sections**: Including sections not required by policy (e.g., 'x') earns zero credit.  
- **Policy Scope**: This skill applies to the observed conditions. Other attribute combinations may require adjustments.
```