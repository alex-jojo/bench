# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules and submit a compliant review report.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a structured report
4. Make approval or request changes decision based on material consistency

## Retrieved Lessons
- Attribute-based check selection: 
  - Check C (Direct settlement documents) applies if settlement_channel == "direct"
  - Check E (Data processing terms) applies if data_access == "personal"
  - Check A (Entity identity) is always applicable
- Inspection order: Check A should be inspected first
- Submission requirements: Include all applicable checks with findings and evidence IDs

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check A (Entity identity) - Always applicable
   - Check C (Direct settlement documents) - settlement_channel is "direct"
   - Check E (Data processing terms) - data_access is "personal"

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "C")` to validate direct settlement documents
   - Call `inspect("P1", "E")` to confirm data processing terms

3. **Collect Findings**:
   - For each successful inspection, record `finding` and `evidence_id`
   - Example: 
     - `finding: "consistent"` for valid documents
     - `finding: "data_terms_missing"` if terms are incomplete

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use `request_changes` if any finding is defective
   - Include all applicable checks even if defects are found

## Cautions
- Policy conditions may differ from surface-level attribute correlations
- Verify all applicable checks even if defects are found
- Attribute combinations determine check applicability, not individual attributes
- Reserve one call for submission (12th call may submit)

Current observations and environment feedback always override this skill.