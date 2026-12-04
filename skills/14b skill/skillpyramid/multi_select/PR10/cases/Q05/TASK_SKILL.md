# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review with conditional check evaluation based on public attributes (settlement region/channel, data access, onsite service, tier)

## Possible Strategies
1. Determine check applicability using supplier attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Inspect each applicable check using inspect(application_id, check_id)
3. Compile findings and evidence IDs from inspections
4. Make final decision based on material consistency

## Retrieved Lessons
- Use supplier-tier and settlement-channel attributes to determine check applicability (from multi-select-pr10-r10)
- Direct settlement_channel requires check C evaluation (from multi-select-pr10-r13)
- Premium supplier_tier may trigger additional verification steps (from multi-select-pr10-r02)

## Execution Checklist
1. For current application profile (data_access: none, onsite_service: true, settlement_channel: direct, settlement_region: overseas, supplier_tier: premium):
   - **Check C (Direct settlement documents)** applies due to direct settlement_channel
   - **Check F (Onsite staff credentials)** applies due to onsite_service: true
   - **Check B (Account ownership)** applies due to supplier_tier: premium
   - **Check A (Entity identity)** is conditionally applicable based on name matching (requires inspection)
   - **Check E (Data processing terms)** does not apply due to data_access: none
   - **Check D (Platform payment authorization)** does not apply due to direct settlement_channel
2. Use inspect function for applicable checks (A, B, C, F)
3. Compile findings and evidence IDs from inspections
4. If any finding is defective, use request_changes; otherwise approve

## Cautions
- Always verify check applicability against current attributes before inspection
- Do not assume check applicability without attribute validation
- Maintain strict evidence tracking for each inspection
- Ensure decision aligns with all inspection findings

Current observations and environment feedback always override this skill.