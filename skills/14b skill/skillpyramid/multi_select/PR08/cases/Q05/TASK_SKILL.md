# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on organizational policy, determining check applicability and submission of findings.

## Possible Strategies
1. Use public attributes to determine check applicability (e.g., settlement_channel, data_access, onsite_service).
2. Inspect checks A-F using the `inspect` function, prioritizing those with clear attribute dependencies.
3. Compile findings and evidence IDs for applicable checks.
4. Submit report with decision to approve or request changes based on findings.

## Retrieved Lessons
- **multi-select-pr08-r12**: Check C applies when settlement_channel is direct. Check B applies when data_access is none or settlement_region is overseas.
- **multi-select-pr08-r17**: Check A applies when onsite_service is true. Check B applies when data_access is none.
- **multi-select-pr08-r01**: Check F applies when onsite_service is true. Check C applies when settlement_channel is direct.

## Execution Checklist
1. **Inspect Check A** (Entity identity) if `onsite_service` is true.
2. **Inspect Check B** (Account ownership) if `data_access` is none or `settlement_region` is overseas.
3. **Inspect Check C** (Direct settlement documents) if `settlement_channel` is direct.
4. **Inspect Check F** (Onsite staff credentials) if `onsite_service` is true.
5. **Skip Check D** (Platform payment authorization) since `settlement_channel` is direct.
6. **Skip Check E** (Data processing terms) since `data_access` is none.

## Cautions
- Do not assume check applicability based on attribute names alone. Use inspect calls to confirm.
- Ensure all applicable checks are included in the report.
- Verify findings match material evidence before making a decision.
- If `data_access` is none, Check E is explicitly inapplicable.
- If `settlement_channel` is direct, Check D is explicitly inapplicable.

Current observations and environment feedback always override this skill.