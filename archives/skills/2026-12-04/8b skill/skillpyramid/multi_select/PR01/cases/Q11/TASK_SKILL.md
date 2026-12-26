# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting compliant reports with approval or change requests.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather evidence
3. Compile findings into a structured report
4. Make approval or change request decision based on material consistency

## Retrieved Lessons
- Use attribute-based rules to determine check requirements:
  - Always required: Check A (Entity Identity), Check B (Account Ownership)
  - Conditional checks: 
    - Check C (Direct Settlement Documents) if settlement_channel == "direct"
    - Check D (Platform Payment Authorization) if settlement_channel == "platform"
    - Check E (Data Processing Terms) if data_access == "personal"
    - Check F (Onsite Staff Credentials) if onsite_service == true
- Maintain mutual exclusivity between Check C and D
- Complete all applicable checks even after defects

## Execution Checklist
1. **Inspect Always Required Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to verify account ownership

2. **Evaluate Conditional Checks**:
   - Since settlement_channel is "direct", call `inspect("P1", "C")` for direct settlement documents
   - Since data_access is "anonymous" and onsite_service is false, skip Checks D, E, and F

3. **Compile Findings**:
   - Collect findings and evidence IDs from successful inspections
   - Verify material consistency for all applicable checks

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve"})` if all findings are consistent
   - Use `request_changes` if any defective findings are detected

## Cautions
- Attribute dependencies may vary between applications
- Material consistency must be verified through inspections
- Report must include only applicable checks with correct findings
- Reserve one call for submission (12th call may submit)
- Check C and D are mutually exclusive; only one should be applied per application

Current observations and environment feedback always override this skill.