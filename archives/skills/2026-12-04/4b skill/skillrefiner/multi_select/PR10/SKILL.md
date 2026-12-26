---
name: pr10-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Applicability Conditions

- Check A: Apply only if entity identity attributes (applicant name and credential name) match.
- Check B: Apply only if account owner's entity ID matches applicant's entity ID.
- Check C: Apply if document number, issuer verification, and validity match application date.
- Check D: Apply only if settlement_channel is 'platform' and authorization entity matches.
- Check E: Apply only if data_access is 'personal' and purpose limitations, access controls, deletion terms are present.
- Check F: Apply only if onsite_service is 'true' and staff credentials are valid.

### Policy Enforcement

- Always inspect all applicable checks regardless of prior findings.
- Submit reports with exactly the applicable checks and their findings/evidence_ids.
- Evaluate each check against current application's attribute values, not previous episodes' data.
- Exclude checks that do not meet attribute-based conditions (e.g., Check E for 'anonymous' data_access, Check F for 'false' onsite_service, Check D for 'direct' settlement_channel).
