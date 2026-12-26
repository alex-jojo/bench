# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based checks and submit a compliance report.

## Possible Strategies
1. Map checks to attributes using policy rules
2. Execute inspect calls for applicable checks
3. Aggregate findings and evidence
4. Make final approval decision based on findings

## Retrieved Lessons
- Use attribute combinations (data_access + settlement_channel) to determine check applicability
- Maintain strict evidence tracking for each check
- Handle overseas settlement_region with platform payment authorization checks
- Validate personal data_access with data processing terms checks

## Execution Checklist
1. Identify applicable checks based on:
   - data_access (personal → check E)
   - settlement_channel (platform → check D)
   - supplier_tier (premium → no specific checks)
   - settlement_region (overseas → no specific checks)
   - onsite_service (false → check F not applicable)
2. Execute inspect calls for applicable checks (D, E)
3. Collect findings and evidence_ids from each inspection
4. If any finding is defective, use request_changes decision
5. Submit report with all applicable checks

## Cautions
- Never assume check applicability based on check name alone
- Always verify all checks even after finding defects
- Respect tool call budget limits (max 12 calls)
- Use only current application_id for all operations
- Inspect defective materials as required by policy

Current observations and environment feedback always override this skill.