# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six supplier application checks (A-F) are applicable based on the application's settlement_region, settlement_channel, data_access, and supplier_tier attributes.

## Possible Strategies
1. Use retrieved skill patterns to map checks to their governing attributes:
   - Check C (Direct settlement documents) depends on settlement_channel and settlement_region
   - Check E (Data processing terms) depends on data_access
   - Check F (Onsite staff credentials) depends on onsite_service
   - Checks A/B are always required per policy

2. Evaluate attribute conditions for each check:
   - For current application: data_access=personal, settlement_channel=direct, settlement_region=overseas, supplier_tier=standard, onsite_service=false

3. Execute inspect calls for applicable checks and compile findings

## Retrieved Lessons
- From supplier-application-check-applicability-rules: Each check is a Boolean function of up to two attributes, independent of material quality
- From multi-select-pr12-r01: Direct settlement checks require validation of document numbers and issuer verification
- From multi-select-pr12-r07: Overseas settlements require special document validation

## Execution Checklist
1. Evaluate check applicability based on attributes:
   - Check A: Always required (entity identity verification)
   - Check B: Always required (account ownership verification)
   - Check C: Applicable (direct channel + overseas region)
   - Check D: Not applicable (platform channel required)
   - Check E: Applicable (personal data access)
   - Check F: Not applicable (onsite_service=false)

2. For each applicable check (A, B, C, E):
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from inspection

3. Compile report:
   - Include all applicable checks with their findings and evidence
   - Use "request_changes" if any finding is defective
   - Use "approve" if all applicable checks are consistent

## Cautions
- Never assume check applicability without evaluating attribute conditions
- Ensure all required checks (A/B) are always included
- Verify that evidence IDs match inspection results for each check
- Do not include checks that are explicitly not applicable based on attributes

Current observations and environment feedback always override this skill.