# Supplier Application Review Policy Based on Conditional Attribute Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by determining applicable checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submitting a report with findings.  

## Possible Strategies  
1. **Attribute-Based Check Selection**:  
   - Check **D** if `settlement_channel = platform` (confirmed in R01, R02, R09).  
   - Check **E** if `data_access = personal` (confirmed in R02, R03, R09).  
   - Check **B** if `supplier_tier = premium` (provisional from R02, R12).  
   - Check **A** if unresolved (always required in R09, R12).  
   - Skip **C** and **F** if `settlement_channel ≠ direct` and `onsite_service = false` (R01, R03).  

2. **Execution**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Submit report with findings and evidence IDs.  

## Retrieved Lessons  
- **supplier-application-review-policy-attribute-based**: Framework for attribute-based check evaluation.  
- **multi-select-pr05-r01**: Confirmed `settlement_channel: platform` triggers Check D.  
- **multi-select-pr05-r09**: `supplier_tier: premium` may trigger Check B.  

## Execution Checklist  
1. **Identify Attributes**:  
   - `settlement_channel = platform` → Check D applies.  
   - `data_access = personal` → Check E applies.  
   - `supplier_tier = premium` → Check B applies (provisional).  
   - `onsite_service = false` → Skip Check F.  
   - No attribute linkage for Check A → Assume required (R09, R12).  

2. **Inspect Checks**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "D")`, `inspect("P1", "E")`.  

3. **Compile Report**:  
   - Include findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; `request_changes` if any defective (e.g., `platform_authorization_invalid`, `data_terms_missing`).  

4. **Submit Report**:  
   - Use `submit_report("P1", {checks: [...], decision: "approve" / "request_changes"})`.  

## Cautions  
- **Check B**: Provisional rule based on `supplier_tier: premium` (needs validation).  
- **Check A**: No attribute linkage; assume required unless evidence rules it out.  
- **Budget**: Use 12 calls (inspect 4 checks + submit = 5 calls).  
- **Defective Material**: Inspect even if material is defective (reward=1).  

Current observations and environment feedback always override this skill.