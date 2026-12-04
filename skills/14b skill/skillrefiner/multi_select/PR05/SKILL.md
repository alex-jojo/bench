---
name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

**Attribute-check mappings:**
- Check A (Entity identity): Only applicable when data_access is 'personal' and credential verification records are present
- Check B (Account ownership): Only applicable when data_access is 'anonymous' and entity ID matching evidence exists
- Check C: Required when settlement_channel='direct'
- Check D: Required when settlement_channel='platform'
- Check E: Required when data_access='personal'
- Check F: Required when onsite_service=true

**Guardrails:**
- Checks A/B require explicit credential/entity ID evidence in the application material
- Check E only applies to personal data access scenarios
- Settlement_channel determines applicability of Checks C/D exclusively
- Onsite_service=true is the sole trigger for Check F
- Supplier_tier and settlement_region have no direct check mappings

## Procedure

Read the current task, apply the policy, and use the available tools to finish.