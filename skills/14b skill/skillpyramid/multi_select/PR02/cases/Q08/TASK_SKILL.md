# Supplier Review Check Applicability Based on Public Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with evidence.

## Possible Strategies
Use the organization's fixed policy to evaluate each check against the supplier's attributes. Inspect applicable checks, compile findings, and submit a report with approval or requested changes.

## Retrieved Lessons
- **supplier-review-check-applicability**: Provides foundation for determining check applicability based on attributes
- **multi-select-pr02-r04**: Demonstrates handling of data_access=personal and settlement_channel=platform
- **multi-select-pr02-r03**: Shows pattern for evaluating settlement_region=overseas and supplier_tier=premium

## Execution Checklist
1. **Identify Public Attributes**: Confirm the application's settlement_region (overseas), settlement_channel (platform), data_access (personal), onsite_service (false), and supplier_tier (premium).
2. **Map Checks to Attributes**: 
   - **Check A** applies when supplier_tier is premium (current: premium).
   - **Check B** applies when settlement_channel is platform AND data_access is anonymous (current: data_access is personal → inapplicable).
   - **Check C** applies when settlement_channel is direct (current: platform → inapplicable).
   - **Check D** applies when settlement_channel is platform (current: platform → applicable).
   - **Check E** applies when data_access is personal (current: personal → applicable).
   - **Check F** applies when onsite_service is true (current: false → inapplicable).
3. **Inspect Applicable Checks**: Use `inspect(application_id, check_id)` for checks A, D, and E.
4. **Compile Findings**: Gather findings and evidence IDs from inspections.
5. **Submit Report**: 
   - If all findings are consistent → decision: `approve`.
   - If any finding is defective → decision: `request_changes`.

## Cautions
- Must strictly follow the organization's policy for check applicability.
- Ensure all applicable checks are inspected even if defects are found.
- Correctly map attributes to check requirements (e.g., platform channel requires check D, personal data access requires check E).

Current observations and environment feedback always override this skill.