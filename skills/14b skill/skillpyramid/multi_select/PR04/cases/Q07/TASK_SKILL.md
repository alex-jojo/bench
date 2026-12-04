# Supplier Application Review Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) using a fixed review policy

## Possible Strategies
1. Map checks to attributes using historical patterns
2. Evaluate check applicability based on profile values
3. Execute inspections for applicable checks
4. Compile findings into a review report
5. Make final approval decision

## Retrieved Lessons
- From multi-select-pr04-r20: 
  - Check C (Direct settlement documents) is required when settlement_channel is direct
  - Check F (Onsite staff credentials) is required when onsite_service is true
  - Check E (Data processing terms) is required when data_access is not "none"
  - Check A (Entity identity) and B (Account ownership) may be universally required or conditional
- From multi-select-pr04-r10:
  - Check F is only required when onsite_service is true
  - Check C is only required when settlement_channel is direct
  - Check E is required when data_access is not "none"

## Execution Checklist
1. Identify profile attributes:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: none
   - onsite_service: true
   - supplier_tier: standard

2. Determine applicable checks:
   - Check C (Direct settlement documents): settlement_channel = direct → applicable
   - Check F (Onsite staff credentials): onsite_service = true → applicable
   - Check E (Data processing terms): data_access = none → inapplicable
   - Check A (Entity identity): no clear attribute dependency → assume applicable
   - Check B (Account ownership): no clear attribute dependency → assume applicable
   - Check D (Platform payment authorization): settlement_channel ≠ platform → inapplicable

3. Execute inspections:
   - Call inspect(P1, A) to verify entity identity
   - Call inspect(P1, B) to verify account ownership
   - Call inspect(P1, C) to verify direct settlement documents
   - Call inspect(P1, F) to verify onsite staff credentials

4. Compile findings:
   - Use evidence IDs from inspection results
   - Record findings for each applicable check

5. Make final decision:
   - If all applicable checks are consistent → approve
   - If any applicable check is defective → request_changes

## Cautions
- Avoid assuming check applicability without evaluating attributes
- Ensure proper handling of evidence IDs from inspection calls
- Respect the 12-call budget limit including submission
- Always complete all applicable checks even if a defect is found
- Check A and B may require additional verification if attribute dependencies are confirmed

Current observations and environment feedback always override this skill.