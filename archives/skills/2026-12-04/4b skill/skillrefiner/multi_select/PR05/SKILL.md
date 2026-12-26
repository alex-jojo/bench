---
name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Fixed Requirements
- **Check A (Entity identity)** and **Check B (Account ownership)** are always required regardless of attribute values.
- All checks must be evaluated against all possible combinations of up to two attributes from: `data_access`, `settlement_channel`, `onsite_service`, `settlement_region`, and `supplier_tier`.

### Attribute-Based Applicability
- Check C applies when `data_access` is 'anonymous' and `supplier_tier` is 'premium'.
- Check D applies when `settlement_channel` is 'direct'.
- Check E applies when `data_access` is 'personal' or 'anonymous' and `settlement_region` is 'overseas'.
- Check F applies when `onsite_service` is 'true' and `supplier_tier` is 'premium'.

### Policy Enforcement
- Inspect all checks systematically based on attribute combinations.
- Complete remaining checks even after finding defects.
- Submit report with exactly applicable checks and findings after all inspections.
- Use `inspect` tool with correct application ID and check ID.
- Ensure `submit_report` includes only applicable checks and decision ('approve' or 'request_changes').

