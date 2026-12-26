# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and tier attributes.

## Possible Strategies
1. Identify applicable checks using settlement_region, settlement_channel, data_access, and supplier_tier attributes.
2. Execute inspect calls for each applicable check.
3. Compile findings and evidence from inspections.
4. Submit final report with appropriate decision.

## Retrieved Lessons
- **multi-select-pr06-r02**: Confirmed that Check C applies when settlement_channel is direct, Check E applies when data_access is personal, and Check F applies when onsite_service is true.
- **multi-select-pr06-r05**: Check B applies when data_access is not "none" (confirmed with current data_access: anonymous).
- **multi-select-pr06-r04**: Check A may be required based on settlement_region, but current settlement_region is domestic (no evidence for applicability).
- **multi-select-pr06-r06**: Check B may be required when supplier_tier is premium (current tier: premium).

## Execution Checklist
1. **Check C (Direct settlement documents)**: 
   - Applicable when `settlement_channel: direct` → Inspect C.
2. **Check B (Account ownership)**: 
   - Applicable when `data_access: anonymous/personal` → Inspect B.
3. **Check A (Entity identity)**: 
   - Unclear dependency, but applied in R02 with `data_access: none` → Inspect A.
4. **Check E (Data processing terms)**: 
   - Applicable when `data_access: personal` → Not applicable (current: anonymous).
5. **Check F (Onsite staff credentials)**: 
   - Applicable when `onsite_service: true` → Not applicable (current: false).
6. **Check D (Platform payment authorization)**: 
   - Applicable when `settlement_channel: platform` → Not applicable (current: direct).

## Cautions
- Must not assume check applicability without attribute verification.
- Requires careful mapping of attributes to check requirements.
- Must follow strict 12-call budget constraint.

Current observations and environment feedback always override this skill.