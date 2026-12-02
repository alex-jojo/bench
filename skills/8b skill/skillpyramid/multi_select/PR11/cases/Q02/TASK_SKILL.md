# Supplier Application Review Skill

This skill provides a structured approach to review supplier applications by determining applicable checks, inspecting materials, and submitting findings based on attribute combinations. The agent must adapt this framework to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks (A-F) based on attribute combinations, inspecting required materials, and submitting a decision (approve/request_changes) using the inspect and submit_report tools.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect each applicable check in parallel
3. Compile findings and submit report with decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability (settlement_channel, data_access, supplier_tier)
- Always inspect Check A (Entity Identity) as it's universally applicable
- Check B (Account Ownership) applies for premium tier or direct settlements
- Check C (Direct Settlement Documents) requires direct channel verification
- Check E (Data Processing Terms) applies for anonymous/personal data access
- Check F (Onsite Staff Credentials) requires onsite_service = true

## Execution Checklist
1. **Determine Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check B (Account Ownership): settlement_channel = "direct" or supplier_tier = "premium"
   - Check C (Direct Settlement Documents): settlement_channel = "direct"
   - Check E (Data Processing Terms): data_access = "anonymous" or "personal"
   - Check F (Onsite Staff Credentials): onsite_service = true

2. **Inspect Materials**:
   - Call `inspect("P1", check_id)` for each applicable check
   - Collect findings and evidence_ids from successful inspections

3. **Submit Report**:
   - Compile findings for all applicable checks
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include evidence_ids from successful inspections

## Cautions
- Stay within 12 tool call budget (inspect + submit_report)
- Handle defective materials by requesting changes
- Verify attribute combinations match historical patterns
- Ensure no duplicate checks in the report

Current observations and environment feedback always override this skill.