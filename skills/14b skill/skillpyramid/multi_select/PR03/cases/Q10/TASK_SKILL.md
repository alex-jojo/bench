# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using conditional checks based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes.

## Possible Strategies
1. Map check requirements to attributes using retrieved skill patterns
2. Execute inspections for applicable checks in parallel
3. Aggregate findings and make final decision based on consistency

## Retrieved Lessons
- Attribute-driven conditional checks require mapping checks to settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier combinations
- Domestic direct settlement with personal data access requires verification of data processing terms (Check E)
- Onsite service (true) requires staff credential verification (Check F)
- Standard tier applications require full check execution

## Execution Checklist
1. Use inspect function for each applicable check:
   - Check A (Entity identity) - Always required (per multi-select-pr03-r05)
   - Check B (Account ownership) - Required when data_access is personal (per multi-select-pr03-r05)
   - Check C (Direct settlement documents) - Required when settlement_channel is direct (per multi-select-pr03-r03)
   - Check E (Data processing terms) - Required when data_access is personal (per multi-select-pr03-r05)
   - Check F (Onsite staff credentials) - Required when onsite_service is true (per multi-select-pr03-r05)
   - Check D (Platform payment authorization) - Not applicable (settlement_channel is direct)
2. Record findings and evidence IDs from inspection results
3. Submit report with all applicable checks and decision:
   - approve if all findings are consistent
   - request_changes if any finding is defective

## Cautions
- Always verify check applicability based on current attributes
- Do not assume check relevance without explicit attribute mapping
- Handle defective material by requesting changes even if other checks pass
- Respect 12-call budget limit with efficient inspection ordering

Current observations and environment feedback always override this skill.