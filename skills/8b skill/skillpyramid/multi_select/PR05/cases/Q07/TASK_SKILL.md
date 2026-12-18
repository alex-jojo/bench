# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier Application Compliance Review: Evaluate applications using attribute-based checks and submit approval or request_changes decisions based on findings.

## Possible Strategies
1. Determine applicable checks using attribute combinations (settlement_channel, data_access, supplier_tier, onsite_service, settlement_region)
2. Inspect all applicable checks in parallel to gather findings and evidence
3. Submit report with findings, evidence IDs, and decision (approve/request_changes)
4. Handle defective findings with request_changes while completing all inspections

## Retrieved Lessons
- multi-select-pr05-r02: Attribute-based check applicability determines required inspections
- multi-select-pr05-r13: Policy limits checks to at most two attribute dependencies
- multi-select-pr05-r17: Standardized workflow for check inspection and reporting

## Execution Checklist
1. **Evaluate Applicability**:
   - Check C (Direct settlement documents) - settlement_channel: direct
   - Check F (Onsite staff credentials) - onsite_service: true
   - Check E (Data processing terms) - data_access: none (may be inapplicable)

2. **Inspect Materials**:
   - Call `inspect("P1", "C")` to verify direct settlement documents
   - Call `inspect("P1", "F")` to validate onsite staff credentials
   - Call `inspect("P1", "E")` to check data processing terms (if applicable)

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection
   - Note defective findings for decision making

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any defective material found
   - Final decision: approve if all applicable checks pass

## Cautions
- Attribute combinations may trigger unexpected check requirements
- Verify material validity before submission
- Complete all inspections even after finding defects
- Some checks (like A/B) may require separate handling based on policy
- Budget constraint: 12 tool calls including submission

Current observations and environment feedback always override this skill.