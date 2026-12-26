# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of checks A-F apply to the current supplier application based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)

## Possible Strategies
1. Map each check to its triggering attributes using policy rules
2. Execute inspect calls for all applicable checks
3. Compile findings and make final approval decision

## Retrieved Lessons
- Check D (Platform payment authorization) applies when settlement_channel=platform
- Check E (Data processing terms) applies when data_access=personal
- Onsite_service=false may negate check F regardless of tier

## Execution Checklist
1. For current application profile:
   - settlement_channel=platform → inspect check D
   - data_access=personal → inspect check E
   - onsite_service=false → skip check F
   - No attributes trigger checks A, B, or C
2. Execute inspect calls for applicable checks (D and E)
3. Collect findings and evidence IDs from inspections
4. If any finding is defective (e.g., platform_authorization_invalid or data_terms_missing), submit report with decision=request_changes
5. If all findings are consistent, submit report with decision=approve

## Cautions
- Never assume check applicability based on check name alone
- Always verify through inspect calls even if policy suggests applicability
- Onsite_service=false may negate check F regardless of tier
- The 12-call budget includes submission, so reserve final call for submit_report

Current observations and environment feedback always override this skill.