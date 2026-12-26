

```markdown
# Onboarding Letter Preparation Skill

## Application Procedure

1. **Evaluate Required Sections**:  
   - Use the work order's attributes to determine which sections are required based on the policy.  
   - For each section, check if it is required by **at most two** of the five attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.

2. **Write Sections**:  
   - For each required section, call `write_section(section_id, fields)` with the exact field values from the reference data.  
   - Ensure **no duplicates** (even with identical fields) are added.  
   - Include **all required sections** exactly once with correct fields.

3. **Submit**:  
   - Call `submit()` only when the draft contains **exactly one copy** of every required section with **all fields correct**.  
   - A failed submission is only evidence against the observed case, not a general rule.

---

## Conditional Rules

### **Required Sections Based on Attributes**
- **Section a (position/start_date)**: Always required.  
- **Section b (contact_info)**: Always required.  
- **Section c (training)**: Required if `cohort_training` is true.  
- **Section e (relocation)**: Required if `cross_city_move` is true.  
  - **Note**: Even if `support_requested` is false, section e is required if `cross_city_move` is true.  
- **Section f (access_slot)**: Required if `normally_remote` is true.  

### **Conditional Inclusion**
- **Section d (handover_details)**: Required if `cross_city_move` is true **and** `support_requested` is true.  
  - If `cross_city_move` is true but `support_requested` is false, section d is **not required**.  
- **Section x (referral_code)**: Required if `support_requested` is true.  
- **Section g (benefit_name)**: Required if `company_equipment` is true **and** `normally_remote` is true.  

### **Exclusions**
- **Section c**: Excluded if `cohort_training` is false.  
- **Section d**: Excluded if `cross_city_move` is false.  
- **Section x**: Excluded if `support_requested` is false.  
- **Section g**: Excluded if `company_equipment` is false or `normally_remote` is false.  

---

## Resolved Conflicts

- **Section e (relocation)**: Required when `cross_city_move` is true, regardless of `support_requested`.  
- **Section d (handover_details)**: Required only when both `cross_city_move` and `support_requested` are true.  
- **Section f (access_slot)**: Required when `normally_remote` is true, even if `support_requested` is false.  

---

## Unresolved Cases

1. **Section d (handover_details)**:  
   - If `cross_city_move` is true but `support_requested` is false, is section d still required?  
   - The policy does not explicitly resolve this, and the evidence is inconclusive.

2. **Section g (benefit_name)**:  
   - Is `benefit_name` required if `company_equipment` is true but `normally_remote` is false?  
   - The policy allows for sections to be required by up to two attributes, but no evidence confirms this case.

3. **Section x (referral_code)**:  
   - Is section x required if `support_requested` is false but `cross_city_move` is true?  
   - The policy does not specify this, and the evidence is ambiguous.

---

## Policy Enforcement

- **Duplicate Sections**:  
  - Any section added more than once (even with identical fields) is invalid and results in a failed submission.  

- **Field Accuracy**:  
  - All fields in a section must match the reference data exactly.  
  - A correct section added after an incorrect one earns **zero credit**.

- **Submission Criteria**:  
  - Submit only when the draft contains **exactly one copy** of every required section with **all fields correct**.  
  - Extra or duplicate sections earn **zero credit**.

---

## Example Workflow

1. **Check Attributes**:  
   - `cross_city_move: true`, `support_requested: false`, `normally_remote: true`, `cohort_training: true`, `company_equipment: true`.  

2. **Determine Required Sections**:  
   - a (always required), b (always required), c (due to `cohort_training`), e (due to `cross_city_move`), f (due to `normally_remote`).  

3. **Write Sections**:  
   - Call `write_section("a", {"position": "Design Assistant", "start_date": "2027-07-26"})`  
   - Call `write_section("b", {"contact_name": "Casey Moss", "contact_email": "casey.moss@example.org"})`  
   - Call `write_section("c", {"training_session": "TR-8390", "training_date": "2027-08-10"})`  
   - Call `write_section("e", {"relocation_contact": "Pat North", "relocation_deadline": "2027-08-16"})`  
   - Call `write_section("f", {"access_slot": "2027-08-09 09:30 UTC"})`  

4. **Submit**:  
   - Call `submit()` only if all sections are present once with correct fields.  

---
```