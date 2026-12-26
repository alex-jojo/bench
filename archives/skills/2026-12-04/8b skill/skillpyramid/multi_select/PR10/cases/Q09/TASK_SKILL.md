# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating check applicability based on attribute combinations, inspecting materials, and submitting findings according to policy requirements.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Document findings and evidence IDs
4. Submit comprehensive review report with decision

## Retrieved Lessons
- Check C (Direct Settlement Documents) applies only when settlement_channel == "direct" (from multi-select-pr10-r13)
- Check E (Data Processing Terms) applies when data_access == "personal" (from multi-select-pr10-r13)
- Check D (Platform Payment Authorization) applies when settlement_channel == "platform" (from multi-select-pr10-r19)
- Check B (Account Ownership) applies when supplier_tier == "standard" (from multi-select-pr10-r19)
- Check A (Entity Identity) is always applicable (from multi-select-pr10-r09)
- Check F (Onsite Staff Credentials) applies only when onsite_service == "true" (from multi-select-pr10-r09)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always applicable
   - Check B (Account Ownership): supplier_tier == "standard" ✅
   - Check C (Direct Settlement Documents): settlement_channel == "direct" ❌ (current value: platform)
   - Check D (Platform Payment Authorization): settlement_channel == "platform" ✅
   - Check E (Data Processing Terms): data_access == "personal" ✅
   - Check F (Onsite Staff Credentials): onsite_service == "true" ❌ (current value: false)

2. **Inspect Required Checks**:
   - Call `inspect("P1", "A")` for Entity Identity
   - Call `inspect("P1", "B")` for Account Ownership
   - Call `inspect("P1", "D")` for Platform Authorization
   - Call `inspect("P1", "E")` for Data Processing Terms

3. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any findings are defective
   - Complete all applicable checks regardless of findings

## Cautions
- Attribute combinations may affect check applicability; ensure all checks are evaluated based on policy rules
- Verify that each check depends on at most two attributes as per policy
- Complete all applicable checks even if a material defect is found
- Reserve one call to finish with `submit_report`

Current observations and environment feedback always override this skill.