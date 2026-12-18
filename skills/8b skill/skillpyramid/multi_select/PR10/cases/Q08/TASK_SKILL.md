# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations and submit a compliance report.

## Possible Strategies
1. Use attribute combinations to identify applicable checks (A-F)
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit final report with decision

## Retrieved Lessons
- Use the supplier_tier, settlement_region, settlement_channel, data_access, and onsite_service attributes to determine check applicability
- Each check depends on at most two attributes as defined by historical observations
- Always inspect all applicable checks regardless of initial findings

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check B (Account Ownership): Required if supplier_tier=premium or settlement_region=overseas  
   - Check D (Platform Payment Authorization): Required if settlement_channel=platform  
   - Check E (Data Processing Terms): Required if data_access=personal or supplier_tier=premium  

2. **Inspect Materials**  
   - Call `inspect("P1", "A")` for entity identity verification  
   - Call `inspect("P1", "B")` for account ownership validation  
   - Call `inspect("P1", "D")` for platform authorization checks  
   - Call `inspect("P1", "E")` for data processing terms review  

3. **Compile Findings**  
   - Collect `finding` and `evidence_id` from each inspection  
   - Verify consistency of all applicable checks  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve"})` if all findings are consistent  
   - Use `request_changes` if any finding is defective  

## Cautions
- Ensure all applicable checks are inspected even if defects are found
- Verify material validity before submission
- Attribute combinations may vary between applications
- Do not assume check requirements based on naming conventions

Current observations and environment feedback always override this skill.