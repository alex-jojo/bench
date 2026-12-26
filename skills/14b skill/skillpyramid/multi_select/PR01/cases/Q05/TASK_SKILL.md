# Supplier Review Check Applicability Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier-application-review: Evaluate which of the six checks (A-F) are conditionally required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a compliance report.  

## Possible Strategies  
1. **Attribute Mapping**:  
   - Use the supplier profile attributes to determine which checks apply.  
   - For example, `settlement_channel=direct` → Check C; `onsite_service=true` → Check F; `supplier_tier=premium` → Check B.  
   - Check A may be required unconditionally or based on `data_access=personal` (unresolved in some trajectories).  

2. **Execution Flow**:  
   - Inspect checks A, B, C, and F based on the current attributes.  
   - Collect findings and evidence IDs for each applicable check.  
   - Submit a report with `approve` if all findings are consistent; otherwise, `request_changes`.  

## Retrieved Lessons  
- **supplier-review-check-applicability-policy**: Provides a framework for mapping checks to attributes.  
- **multi-select-pr01-r04**: Confirmed that `settlement_channel=direct` triggers Check C and `onsite_service=true` triggers Check F.  
- **multi-select-pr01-r11**: Identified that `supplier_tier=premium` triggers Check B.  
- **multi-select-pr01-r02**: Suggested Check A may be required unconditionally or when `data_access=personal`.  

## Execution Checklist  
1. **Inspect Check A (Entity identity)**:  
   - **Condition**: Unresolved, but may apply unconditionally or when `data_access=personal`.  
   - **Action**: Call `inspect("P1", "A")`.  

2. **Inspect Check B (Account ownership)**:  
   - **Condition**: `supplier_tier=premium`.  
   - **Action**: Call `inspect("P1", "B")`.  

3. **Inspect Check C (Direct settlement documents)**:  
   - **Condition**: `settlement_channel=direct`.  
   - **Action**: Call `inspect("P1", "C")`.  

4. **Inspect Check F (Onsite staff credentials)**:  
   - **Condition**: `onsite_service=true`.  
   - **Action**: Call `inspect("P1", "F")`.  

5. **Compile Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - Use `submit_report("P1", report)` with `decision=approve` if all findings are consistent; otherwise, `request_changes`.  

## Cautions  
- **Check A**: May require additional validation beyond attributes (e.g., credential validity).  
- **Check B**: Confirmed for `supplier_tier=premium`, but ensure no other attributes override this.  
- **Check D and E**: Not applicable here (`settlement_channel=direct`, `data_access=none`).  
- **Unresolved Conditions**: Check A’s dependency on attributes is not fully confirmed; inspect it regardless.  

Current observations and environment feedback always override this skill.