# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required materials, and submitting findings with a decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect materials for each applicable check
3. Collect findings and evidence IDs
4. Submit report with approval or change request

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when supplier_tier is standard or data_access is anonymous
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check E (Data Processing Terms) applies when data_access is personal
- Check F (Onsite Staff Credentials) applies when onsite_service is true

## Execution Checklist
1. Inspect check A (Entity Identity) using `inspect("P1","A")`
2. Inspect check B (Account Ownership) using `inspect("P1","B")`
3. Inspect check C (Direct Settlement Documents) using `inspect("P1","C")`
4. Verify findings from inspections:
   - Check A: Must show consistent entity identity
   - Check B: Must show account owner match
   - Check C: Must show valid direct settlement documents
5. Compile findings with evidence IDs from inspections
6. Submit report with all applicable checks and findings using `submit_report("P1",{checks:[...],decision:"approve"})`

## Cautions
- Complete all applicable checks even if defects are found
- Use `request_changes` if any findings are defective
- Attribute combinations may affect multiple checks
- Policy rules override intuitive expectations
- Material quality doesn't affect applicability

Current observations and environment feedback always override this skill.