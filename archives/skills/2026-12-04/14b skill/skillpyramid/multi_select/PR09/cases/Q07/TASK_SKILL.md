# Supplier Application Check Conditional Review  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier application checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a structured report.  

## Possible Strategies  
1. **Attribute Evaluation**: Use rules from retrieved skills to determine which checks are required.  
   - Check A: Always required.  
   - Check C: Required if `settlement_channel` is direct.  
   - Check F: Required if `onsite_service` is true.  
   - Other checks (B, D, E) may not apply based on current attributes.  
2. **Inspection**: Use `inspect()` for applicable checks (A, C, F).  
3. **Report Compilation**: Submit findings and evidence IDs, and decide `approve` or `request_changes` based on consistency.  

## Retrieved Lessons  
- **conditional-check-application-based-on-public-attributes**: Provides framework for determining check applicability based on attributes.  
- **multi-select-pr09-r06**: Confirms Check C applies for `settlement_channel: direct`, Check F for `onsite_service: true`.  
- **multi-select-pr09-r07**: Highlights that Check E is inapplicable for `data_access: none`.  

## Execution Checklist  
1. **Identify Applicable Checks**:  
   - Check A (always required).  
   - Check C (`settlement_channel: direct`).  
   - Check F (`onsite_service: true`).  

2. **Inspect Checks**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "C")`, `inspect("P1", "F")`.  
   - Record findings and evidence IDs (e.g., M1 for A, M3 for C, M6 for F).  

3. **Compile Report**:  
   - Include checks A, C, F with their findings and evidence IDs.  
   - Use `approve` if all findings are consistent; `request_changes` if any finding is defective.  

4. **Submit Report**:  
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" })`.  

## Cautions  
- **Budget Constraint**: Use only 3 calls for inspections and 1 for submission (total 4 calls).  
- **Material Validity**: Defective findings (e.g., `subject_identity_mismatch`) still require inclusion in the report.  
- **Attribute-Specific Rules**: Do not assume checks like B or D apply unless explicitly triggered by attributes.  

Current observations and environment feedback always override this skill.