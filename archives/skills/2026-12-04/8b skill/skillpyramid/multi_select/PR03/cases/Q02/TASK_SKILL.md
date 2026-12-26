# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating required checks based on settlement parameters, data access, and tier classification, then submit a report with approval or change request.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect each applicable check to verify compliance
3. Compile findings with evidence IDs
4. Submit final report with approval or change request

## Retrieved Lessons
- Check A (Entity Identity) applies when supplier_tier is premium
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check E (Data Processing Terms) applies when data_access is anonymous and supplier_tier is premium
- Check D (Platform Payment Authorization) does not apply when settlement_channel is direct
- Check B (Account Ownership) applies when data_access is none
- Check F (Onsite Staff Credentials) applies when onsite_service is true

## Execution Checklist
1. **Check Applicability**:
   - Check A: supplier_tier == "premium" ✅
   - Check C: settlement_channel == "direct" ✅
   - Check E: data_access == "anonymous" AND supplier_tier == "premium" ✅
   - Check D: settlement_channel != "direct" ❌ (not applicable)
   - Check B: data_access == "none" ❌ (not applicable)
   - Check F: onsite_service == true ❌ (not applicable)

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "C")` for Direct Settlement Documents
   - Call `inspect("P1", "E")` for Data Processing Terms

3. **Submit Report**:
   - Include findings from all applicable checks
   - Use `request_changes` if any findings are defective
   - Use `approve` if all findings are consistent

## Cautions
- Ensure correct check order to avoid budget exhaustion
- Verify attribute dependencies before inspection
- Maintain submission within tool_call_budget limit
- Material defects (e.g., missing terms) trigger request_changes
- Repeated inspections or zero-reward calls do not confirm inapplicability

Current observations and environment feedback always override this skill.