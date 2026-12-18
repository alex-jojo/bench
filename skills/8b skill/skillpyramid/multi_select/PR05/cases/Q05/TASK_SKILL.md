# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks using attribute-based rules and submitting a review decision based on inspection findings.

## Possible Strategies
1. Determine applicable checks using attribute-based logic:
   - Check C (Direct settlement documents) applies when settlement_channel is direct
   - Check F (Onsite staff credentials) applies when onsite_service is true
   - Check B (Account ownership) applies when supplier_tier is premium
   - Check A (Entity identity) is always applicable
2. Inspect all applicable checks to verify material validity
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- Use attribute-based logic to determine check applicability
- Inspect all applicable checks regardless of initial findings
- Submit a report with all applicable checks and decision (approve/request_changes)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check C (Direct settlement documents) - settlement_channel is direct
   - Check F (Onsite staff credentials) - onsite_service is true
   - Check B (Account ownership) - supplier_tier is premium
   - Check A (Entity identity) - always applicable

2. **Inspect Checks**:
   - Call `inspect("P1", "C")` to verify direct settlement documents
   - Call `inspect("P1", "F")` to verify onsite staff credentials
   - Call `inspect("P1", "B")` to verify account ownership
   - Call `inspect("P1", "A")` to verify entity identity

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection
   - Check for defective material (e.g., "direct_settlement_material_invalid")

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any check has defective findings
   - Use `approve` if all checks pass

## Cautions
- Ensure checks are evaluated based on exactly two attributes maximum
- Do not assume requirements based on check names
- Complete all applicable checks even after finding defects
- Reserve one call to submit the final report

Current observations and environment feedback always override this skill.