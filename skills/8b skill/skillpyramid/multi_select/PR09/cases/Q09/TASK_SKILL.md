# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically determine applicable checks for supplier applications based on attribute dependencies, inspect required checks, and submit findings according to policy rules.

## Possible Strategies
1. Always perform entity verification checks (A and B) first
2. Inspect platform payment authorization (D) due to platform settlement channel
3. Check data processing terms (E) due to personal data access
4. Verify all findings and submit report with appropriate decision

## Retrieved Lessons
- Entity verification checks (A/B) are always required regardless of attributes
- Platform payment authorization (D) is required when settlement_channel is platform
- Data processing terms (E) are required when data_access is personal
- Onsite service checks (F) are only required when onsite_service is true
- Settlement region (domestic/overseas) affects direct settlement document checks (C) when channel is direct

## Execution Checklist
1. Inspect Check A (Entity identity) - Always required
2. Inspect Check B (Account ownership) - Always required
3. Inspect Check D (Platform payment authorization) - Settlement_channel is platform
4. Inspect Check E (Data processing terms) - Data_access is personal
5. Verify all findings for consistency
6. Submit report with findings and decision

## Cautions
- Entity verification checks must be completed before other validations
- Platform payment authorization is required for platform settlements
- Data processing terms are mandatory for personal data access
- Always inspect all applicable checks even after finding defects
- Use request_changes if any findings are defective, otherwise approve

Current observations and environment feedback always override this skill.