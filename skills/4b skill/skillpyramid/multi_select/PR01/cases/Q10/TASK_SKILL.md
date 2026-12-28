# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications against predefined checks based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Use retrieved lessons to determine applicability of each check.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (multi-select-pr01-r01, multi-select-pr01-r03).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel = "direct"` (multi-select-pr01-r01, multi-select-pr01-r08).
- **Check E (Data Processing Terms)**: Required when `data_access = "personal"` (multi-select-pr01-r01, multi-select-pr01-r03).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service = true` (multi-select-pr01-r01, multi-select-pr01-r08).
- **Check B (Account Ownership)**: Unresolved; may depend on `supplier_tier` (multi-select-pr01-r04, multi-select-pr01-r10).
- **Check D (Platform Payment Authorization)**: Not required when `settlement_channel = "direct"` (multi-select-pr01-r01, multi-select-pr01-r10).

## Execution Checklist
1. **Check A**: Always apply.  
   - **Condition**: No attribute dependency.  
   - **Action**: Inspect using `inspect("P1", "A")`.  

2. **Check C**: Apply if `settlement_channel = "direct"`.  
   - **Condition**: `settlement_channel = "direct"` (current case).  
   - **Action**: Inspect using `inspect("P1", "C")`.  

3. **Check E**: Apply if `data_access = "personal"`.  
   - **Condition**: `data_access = "personal"` (current case).  
   - **Action**: Inspect using `inspect("P1", "E")`.  

4. **Check F**: Apply if `onsite_service = true`.  
   - **Condition**: `onsite_service = true` (current case).  
   - **Action**: Inspect using `inspect("P1", "F")`.  

5. **Check B/D**: Skip unless attributes match inferred rules.  
   - **Check B**: Skip if `supplier_tier = "standard"`.  
   - **Check D**: Skip if `settlement_channel = "direct"`.  

6. **Submit Report**:  
   - **Action**: Use `submit_report("P1", {checks: [...], decision: "approve"})`.  

## Cautions
- **Check B**: Unresolved applicability; only include if `supplier_tier = "premium"`.  
- **Check D**: Not required for `settlement_channel = "direct"`.  
- **Check A/E/F**: Always required based on current attributes.  
- **Final Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  
- **Budget**: Reserve one call for submission; inspect all applicable checks first.  

Current observations and environment feedback always override this skill.