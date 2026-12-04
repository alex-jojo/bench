# Supplier Application Check Applicability Rules  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) are applicable for a supplier application based on public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) and conditional rules derived from historical data.  

## Possible Strategies  
1. **Attribute Evaluation**: Use the current application's public attributes to identify applicable checks.  
2. **Rule Application**: Apply provisional rules from historical data (e.g., Check C applies if `settlement_channel == "direct"`).  
3. **Inspection Execution**: Use `inspect(application_id, check_id)` for each applicable check.  
4. **Report Submission**: Submit findings and evidence IDs, using `approve` if all findings are consistent or `request_changes` if any defective findings are detected.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**: Framework for determining check applicability based on attributes.  
- **multi-select-pr12-r01**: Check B applies if `onsite_service == true`; Check D applies if `settlement_channel == "platform"`; Check E applies if `data_access != "none"`.  
- **multi-select-pr12-r09**: Check D applies if `settlement_channel == "platform"`; Check E applies if `data_access != "none"`.  
- **multi-select-pr12-r14**: Check C does not apply if `settlement_channel == "direct"` (contradicts other rules; requires verification).  
- **multi-select-pr12-r03**: Check C applies if `settlement_channel == "direct"`; Check E applies if `data_access == "anonymous"` or `"personal"`; Check F applies if `onsite_service == true`.  

## Execution Checklist  
1. **Evaluate Attributes**:  
   - Current application:  
     - `settlement_region`: domestic  
     - `settlement_channel`: direct  
     - `data_access`: personal  
     - `onsite_service`: true  
     - `supplier_tier`: standard  

2. **Determine Applicable Checks**:  
   - **Check B (Account ownership)**: `onsite_service == true` → **Applicable** (from R01).  
   - **Check C (Direct settlement documents)**: `settlement_channel == "direct"` → **Applicable** (from R03, R09).  
   - **Check D (Platform payment authorization)**: `settlement_channel == "direct"` → **Inapplicable** (from R03, R09).  
   - **Check E (Data processing terms)**: `data_access == "personal"` → **Applicable** (from R03, R09).  
   - **Check F (Onsite staff credentials)**: `onsite_service == true` → **Applicable** (from R01, R03).  
   - **Check A (Entity identity)**: No clear attribute dependency → **Unresolved** (inspect tentatively if budget allows).  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "B")`, `inspect("P1", "C")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  
   - If budget allows, tentatively inspect `inspect("P1", "A")` (unresolved).  

4. **Submit Report**:  
   - Include findings for B, C, E, F (and A if inspected).  
   - Use `decision: "approve"` if all findings are consistent (e.g., `finding: "consistent"`).  
   - Use `decision: "request_changes"` if any defective findings (e.g., `finding: "subject_identity_mismatch"`).  

## Cautions  
- **Unresolved Checks**: Check A and Check C may have conflicting rules (e.g., R14 says Check C does not apply for `direct`, but R03 says it does). Verify with additional data.  
- **Budget Constraints**: Limit inspections to confirmed applicable checks to avoid exhausting the 12-call budget.  
- **Defective Material**: Even if a check is applicable, defective findings (e.g., `data_terms_missing`) require `request_changes`.  
- **Attribute Dependencies**: Do not assume always/never rules for untested attributes (e.g., Check B may depend on `supplier_tier` or other factors).  

Current observations and environment feedback always override this skill.