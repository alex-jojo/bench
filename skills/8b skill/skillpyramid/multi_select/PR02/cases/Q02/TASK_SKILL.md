# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required materials, and submit a decision (approve/request_changes) within the tool call budget.

## Possible Strategies
1. Determine applicable checks using attribute-based conditions from check-applicability-rules
2. Inspect required checks in any order while conserving tool call budget
3. Collect findings and evidence IDs from successful inspections
4. Submit final report with decision based on findings

## Retrieved Lessons
- Check F (Onsite Staff Credentials) requires `onsite_service: true` and `supplier_tier: premium` (not applicable here)
- Check B (Account Ownership) requires `supplier_tier: premium` (applicable)
- Check C (Direct Settlement Documents) requires `settlement_channel: direct` (applicable)
- Check A (Entity Identity) is always applicable
- Check E (Data Processing Terms) requires `data_access: personal` (not applicable)
- Check D (Platform Payment Authorization) requires `settlement_channel: platform` (not applicable)

## Execution Checklist
1. **Determine Applicability**  
   - Check A (always applicable)  
   - Check B (supplier_tier: premium)  
   - Check C (settlement_channel: direct)  

2. **Inspect Checks**  
   - Call `inspect("P1", "A")` for Entity Identity  
   - Call `inspect("P1", "B")` for Account Ownership  
   - Call `inspect("P1", "C")` for Direct Settlement Documents  

3. **Collect Findings**  
   - Store `finding` and `evidence_id` from each successful inspection  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Use `approve` if all findings are consistent, `request_changes` if any defective findings exist  

## Cautions
- Do not inspect checks with no attribute dependency (e.g., Check A) unless explicitly required
- Complete all applicable checks even if defects are found
- Monitor tool call budget (12 calls max)
- Verify findings align with attribute-based conditions from check-applicability-rules

Current observations and environment feedback always override this skill.