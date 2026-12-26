# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application by identifying applicable checks based on attributes, inspecting required checks, and submitting a compliant report with findings and decision.

## Possible Strategies
1. Use attribute-based rules to determine applicable checks (A, B, C, F)
2. Inspect each applicable check using `inspect(application_id, check_id)`
3. Collect findings and evidence IDs from inspections
4. Submit a report with findings and decision (approve/request_changes)

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check A (Entity Identity) is always required
  - Check B (Account Ownership) required for premium tier
  - Check C (Direct Settlement Documents) required for direct channel
  - Check F (Onsite Staff Credentials) required for onsite service

## Execution Checklist
1. **Check A**: `inspect("P1", "A")` - Verify entity identity consistency
2. **Check B**: `inspect("P1", "B")` - Compare account owner entity ID
3. **Check C**: `inspect("P1", "C")` - Validate direct settlement documents
4. **Check F**: `inspect("P1", "F")` - Confirm onsite staff credentials
5. **Submit Report**: 
   - Compile findings from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Complete all applicable checks even if defects are found
- Use exact check_id values from the application
- Reserve one call for submission (12th call may submit)
- Handle defective findings with `request_changes` but continue inspections

Current observations and environment feedback always override this skill.