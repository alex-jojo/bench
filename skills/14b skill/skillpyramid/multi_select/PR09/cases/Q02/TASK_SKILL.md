# Supplier Application Review with Attribute-Based Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally applying checks based on public attributes (supplier_tier, data_access, settlement_channel, onsite_service, settlement_region) and submitting findings.

## Possible Strategies
1. Identify applicable checks using attribute-based rules derived from historical trajectories
2. Execute inspections for each applicable check using the inspect() function
3. Compile findings into a structured report with submit_report()

## Retrieved Lessons
- From supplier-application-review-abstract: Use attribute-based rules to determine check applicability, not check names
- From multi-select-pr09-r02: Check A applies when supplier_tier=premium, Check C applies when settlement_channel=direct and settlement_region=domestic
- From multi-select-pr09-r17: Check A applies when settlement_region=domestic, Check C does not apply when settlement_channel=platform

## Execution Checklist
1. **Identify Application Attributes**:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: premium

2. **Determine Applicable Checks**:
   - Check A (Entity identity): supplier_tier=premium → Applicable
   - Check C (Direct settlement documents): settlement_channel=direct and settlement_region=domestic → Applicable
   - Check E (Data processing terms): data_access=anonymous → Inapplicable
   - Check F (Onsite staff credentials): onsite_service=false → Inapplicable
   - Check B (Account ownership): data_access=anonymous → Inapplicable
   - Check D (Platform payment authorization): settlement_channel=direct → Inapplicable

3. **Execute Inspections**:
   - Call `inspect("P1", "A")` for Entity identity
   - Call `inspect("P1", "C")` for Direct settlement documents

4. **Compile Findings**:
   - Use findings and evidence IDs from successful inspections
   - If any finding is defective, submit `request_changes`

5. **Submit Report**:
   - Include only applicable checks (A and C) with their findings and evidence IDs
   - Decision: `approve` if all findings are consistent, `request_changes` if any finding is defective

## Cautions
- Do not assume check applicability based on check names (e.g., "platform" in Check D does not imply applicability for direct settlements)
- Always verify check requirements against current attributes
- Ensure all applicable checks are inspected before submission
- Respect the 12-call budget limit (reserve one call for submission)

Current observations and environment feedback always override this skill.