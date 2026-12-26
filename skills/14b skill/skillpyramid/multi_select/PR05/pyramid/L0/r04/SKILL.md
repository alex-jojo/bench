---
name: multi-select-pr05-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R04)
1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R04: `settlement_channel: direct` → Check C was inspected and found consistent.  
   - Evidence: `observation.reward=1` for first inspection of C.  

2. **Check F (Onsite staff credentials)** may apply when **onsite_service is true**.  
   - Observed in R04: `onsite_service: true` but Check F was **not inspected**.  
   - **Unresolved**: No evidence confirms applicability of Check F for `onsite_service: true`. May require further testing.  

3. **Check A (Entity identity)** and **Check B (Account ownership)**:  
   - No clear attribute dependency inferred. Both were inspected in R04, but their applicability may not depend on the public attributes (e.g., `supplier_name`, `account_owner_entity_id` are not part of the public attributes).  
   - **Unresolved**: Cannot confirm if these checks are always required or tied to other attributes.  

4. **Check D (Platform payment authorization)** and **Check E (Data processing terms)**:  
   - Not inspected in R04.  
   - **Unresolved**: No evidence to determine their conditions.  

---

#### Procedure for Applying Rules
1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include findings in the report if applicable.  

2. **Inspect Check F** if `onsite_service == true` (tentative rule).  
   - Use `inspect(application_id, "F")` and include findings in the report.  

3. **Inspect Checks A and B** unconditionally (tentative), but note that their applicability may not depend on public attributes.  

4. **Ignore Checks D and E** unless further evidence links them to attributes like `settlement_channel == "platform"` or `data_access == "personal"`.  

5. **Submit Report**:  
   - Include only checks with `finding != "defective"`.  
   - Use `submit_report(application_id, report)` with findings and evidence IDs from successful inspections.  

---

#### Unresolved Cases
- **Check A and B**: No attribute dependency confirmed. May require additional trajectories to determine if they are always required or tied to other factors.  
- **Check D and E**: No evidence of applicability in R04. Need further testing to identify conditions (e.g., `settlement_channel == "platform"` for D, `data_access == "personal"` for E).  
- **Check F**: Tentative rule based on `onsite_service: true` in R04, but not tested.  

#### Notes
- A single trajectory (R04) cannot establish definitive "always/never" rules.  
- Use `inspect` for all checks if uncertain, but prioritize based on observed attributes.  
- Example evidence:  
  - R04: `settlement_channel: direct` → Check C required.  
  - R04: `onsite_service: true` → Check F untested.  

--- 

This skill is provisional and requires validation with additional trajectories.
