# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using attribute-driven conditional checks (A-F) and submit a structured report with findings and decisions.

## Possible Strategies
1. **Identify Public Attributes**: Use settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier to determine applicable checks.
2. **Conditional Inspection**: 
   - Check C (Direct settlement documents) if settlement_channel = direct.
   - Check E (Data processing terms) if data_access ≠ none.
   - Check A/B if supplier_tier = premium or settlement_channel = platform (unresolved conditions).
3. **Submit Report**: Include findings for all applicable checks and use `approve` if consistent, `request_changes` if defective.

## Retrieved Lessons
- **supplier-review-policy-framework**: Attribute-driven conditional checks require inspection based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
- **multi-select-pr03-r13**: Check E is required when data_access is anonymous or personal. Check C may be required when settlement_channel is direct.
- **multi-select-pr03-r03**: Check C was not required in one trajectory with direct settlement, but this may vary. Check E is likely required for non-"none" data_access.

## Execution Checklist
1. **Inspect Check C** (Direct settlement documents) because settlement_channel = direct.
2. **Inspect Check E** (Data processing terms) because data_access = anonymous.
3. **Do not inspect Check A/B** (Entity identity, Account ownership) because supplier_tier = standard and settlement_channel = direct.
4. **Do not inspect Check D/F** (Platform payment authorization, Onsite staff credentials) because settlement_channel ≠ platform and onsite_service = false.
5. **Submit Report** with findings from Check C and E. Use `approve` if both are consistent, `request_changes` if any finding is defective.

## Cautions
- **Unresolved Conditions**: Check A/B applicability for standard tier or direct settlement is not confirmed. Inspect if additional data suggests relevance.
- **Check C Applicability**: Direct settlement may require Check C, but historical data shows conflicting results. Confirm with inspection.
- **Check E Dependency**: Data processing terms are required for non-"none" data_access, but validate findings for completeness (purpose limitations, access controls, deletion terms).

Current observations and environment feedback always override this skill.