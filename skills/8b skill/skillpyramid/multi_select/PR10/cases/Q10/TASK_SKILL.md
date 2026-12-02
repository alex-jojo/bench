# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attributes, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect each applicable check using the inspect tool
3. Compile findings and submit a report with decision

## Retrieved Lessons
- Check C (Direct Settlement Documents) applies when settlement_channel == "direct"
- Check E (Data Processing Terms) applies when data_access == "personal" or supplier_tier == "standard"
- Check B (Account Ownership) applies when onsite_service == "true" or supplier_tier == "standard"
- Check F (Onsite Staff Credentials) applies when onsite_service == "true"
- Check A (Entity Identity) has unresolved applicability
- Check D (Platform Payment Authorization) has unresolved applicability

## Execution Checklist
1. **Check Applicability**:
   - Check C: settlement_channel is "direct" ✅
   - Check E: data_access is "personal" ✅
   - Check B: onsite_service is "true" ✅
   - Check F: onsite_service is "true" ✅

2. **Inspect Required Checks**:
   - Call inspect(P1,C) for direct settlement documents
   - Call inspect(P1,E) for data processing terms
   - Call inspect(P1,B) for account ownership
   - Call inspect(P1,F) for onsite staff credentials

3. **Submit Report**:
   - Include findings and evidence IDs from inspections
   - Use request_changes if any findings are defective
   - Complete remaining checks even after defects

## Cautions
- Attribute combinations determine check applicability
- Limited tool call budget (12 calls)
- Must complete all applicable checks before submission
- Defective findings require request_changes decision
- Check A and D have unresolved applicability rules

Current observations and environment feedback always override this skill.