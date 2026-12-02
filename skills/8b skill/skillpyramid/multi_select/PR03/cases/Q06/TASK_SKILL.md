# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting materials, compiling findings, and submitting compliant reports.

## Possible Strategies
1. Determine applicable checks using attribute interactions
2. Execute inspections within tool call budget
3. Compile valid findings with evidence IDs
4. Submit final decision with complete report

## Retrieved Lessons
- Check B (Account ownership) applies when data_access is none
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Check A (Entity identity) is always applicable
- Inspect checks in the order of B → D → A for optimal budget use
- Submit report with all applicable checks and findings

## Execution Checklist
1. **Check Applicability**:
   - **Check B**: data_access == "none" ✅
   - **Check D**: settlement_channel == "platform" ✅
   - **Check A**: Always applicable ✅

2. **Inspect Materials**:
   - Call `inspect("P1", "B")` for account ownership verification
   - Call `inspect("P1", "D")` for platform authorization check
   - Call `inspect("P1", "A")` for entity identity validation

3. **Submit Report**:
   - Include findings from all applicable checks
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any findings are defective

## Cautions
- Defective materials (e.g., account_owner_mismatch) require re-inspection
- Tool call budget limits inspection depth
- Policy rules override material quality assessments
- Always verify findings before submission

Current observations and environment feedback always override this skill.