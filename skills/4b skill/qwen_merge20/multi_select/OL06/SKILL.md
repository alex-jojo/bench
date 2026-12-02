

```markdown
# Onboarding Letter Section Inclusion Skill (OL06)

## Application Procedure
1. **Evaluate Flags**: Check the five attributes (`cohort_training`, `cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`) against the work order.
2. **Determine Required Sections**: Include sections based on the policy and attribute conditions. Each section must be included exactly once with correct fields.
3. **Write Sections**: Use `write_section(section, fields)` for each required section, ensuring fields match the reference data.
4. **Submit**: Call `submit()` only when the draft contains exactly one copy of every required section with correct fields.

---

## Conditional Rules

### **Required Sections**
- **Section a (Position/Start Date)**: Always required.  
- **Section b (Contact Info)**: Required if `cross_city_move: true` or `support_requested: true`.  
- **Section d (Handover)**: Required if `cross_city_move: true`.  
- **Section e (Relocation)**: Required if `support_requested: true` or `cross_city_move: true`.  
- **Section f (Access Slot)**: Required if `normally_remote: true`.  
- **Section c (Training)**: Required if `cohort_training: true` and `support_requested: true`.  
- **Section x (Referral Code)**: Not required in this instance.  

### **Excluded Sections**
- **Section c (Training)**: Excluded if `support_requested: false` (even if `cohort_training: true`).  
- **Section g (Benefit Name)**: Not required in this instance.  
- **Section d (Handover)**: Excluded if `cross_city_move: false`.  

### **Field Validation**
- All fields in included sections must match the reference data.  
- Duplicates (e.g., section a added twice) are invalid and result in zero credit for subsequent steps.  

---

## Unresolved Cases
1. **Section c (Training)**:  
   - Conflicting evidence: R01 states it is excluded when `support_requested: false`, while R04 includes it when `cohort_training: true`.  
   - **Resolution**: Section c is included only if both `cohort_training: true` and `support_requested: true`. If `support_requested: false`, it is excluded regardless of `cohort_training`.

2. **Section e (Relocation)**:  
   - Conflicting evidence: R05 and R06 include it when `cross_city_move: true` and `support_requested: true`, while R07 excludes it when `support_requested: false`.  
   - **Resolution**: Section e is required if `support_requested: true` or `cross_city_move: true`. If `support_requested: false` and `cross_city_move: false`, it is excluded.

3. **Section f (Access Slot)**:  
   - Conflicting evidence: R04 includes it when `normally_remote: true`, while R07 excludes it when `normally_remote: false`.  
   - **Resolution**: Section f is required if `normally_remote: true`. If `normally_remote: false`, it is excluded.

---

## Policy Notes
- **Fixed Policy**: All sections are required based on the five attributes. If a section is not included, it is due to a policy exception or untested condition.  
- **Field Accuracy**: Incorrect field values in included sections invalidate the draft, even if the section ID is correct.  
- **Duplicates**: Adding the same section twice (e.g., section a) is invalid and results in zero credit for the second addition.

---

## Example Workflow
1. **Check Flags**:  
   - `cohort_training: true`, `cross_city_move: true`, `support_requested: true`, `normally_remote: true`.  
2. **Include Sections**:  
   - `a`, `b`, `d`, `e`, `f`, `c`.  
3. **Write Sections**:  
   - `write_section("a", {position: "Office Coordinator", start_date: "2027-08-09"})`  
   - `write_section("b", {contact_name: "Chris Lane", contact_email: "chris.lane@example.com"})`  
   - `write_section("d", {handover_method: "courier delivery", handover_date: "2027-11-19"})`  
   - `write_section("e", {relocation_contact: "Chris Lane", relocation_deadline: "2027-11-29"})`  
   - `write_section("f", {access_slot: "2027-09-06 14:00 UTC"})`  
   - `write_section("c", {training_session: "TR-8158", training_date: "2027-11-25"})`  
4. **Submit**:  
   - `submit()` when all sections are correctly included with no duplicates.

---

## Final Notes
- **Task Success**: Only guaranteed if all required sections are included once with correct fields.  
- **Unresolved**: Section g (benefit_name) and section c (training) may require further testing for policy alignment.  
- **Policy Gap**: The inclusion of sections like `c` or `g` depends on unobserved attributes not explicitly tied to the five flags.  
```