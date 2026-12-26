# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and inspection findings.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from retrieved skills
2. Inspect each applicable check using the inspect function
3. Compile findings and evidence IDs from inspections
4. Submit report with decision based on findings

## Retrieved Lessons
- Check E (Data processing terms) applies when data_access is personal (R02, R07, R10)
- Check C (Direct settlement documents) applies when settlement_channel is direct (R02, R07, R10)
- Check F (Onsite staff credentials) applies when onsite_service is true (R07, R10)
- Check A (Entity identity) and B (Account ownership) may be always required (R10) or only when supplier_tier is premium (R02, R04)
- Check D (Platform payment authorization) applies when settlement_channel is platform (R10, R16)

## Execution Checklist
1. Identify current application attributes:
   - settlement_channel: direct
   - data_access: personal
   - onsite_service: false
   - supplier_tier: standard

2. Determine applicable checks:
   - Check C (direct settlement channel)
   - Check E (personal data access)
   - Check F (onsite_service false → not applicable)
   - Check A/B (supplier_tier standard → uncertain, but R10 suggests always required)
   - Check D (settlement_channel direct → not applicable)

3. Execute inspections:
   - inspect(P1, C)
   - inspect(P1, E)
   - inspect(P1, A) [if required]
   - inspect(P1, B) [if required]

4. Compile findings:
   - Use evidence IDs from inspection results
   - Check for defective findings (e.g., direct_settlement_material_invalid)

5. Submit report:
   - Include all applicable checks with findings
   - Use request_changes if any finding is defective
   - Use approve if all findings are consistent

## Cautions
- Do not assume check applicability based on check names alone
- Resolve conflicts between retrieved skills by prioritizing rules with explicit attribute dependencies
- Always validate check applicability through inspection, even for checks with uncertain conditions
- Reserve one call for final submission to ensure all applicable checks are included

Current observations and environment feedback always override this skill.