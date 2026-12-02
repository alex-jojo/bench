---
name: supplier-check-applicability-rules
description: |
  Determines applicable checks based on application attributes with reusable settlement channel logic
---

# Supplier Check Applicability Rules

## Purpose
Identifies which checks apply based on application attributes using reusable settlement channel logic.

## When to Use
Use this skill when evaluating supplier applications with settlement_channel, data_access, or onsite_service attributes.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- data_access: "none", "anonymous", or "personal"
- onsite_service: boolean

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]
2. If data_access is "personal", apply Check E (Data Processing Terms)
3. If onsite_service is true, apply Check F (Onsite Staff Credentials)
4. Always apply Check A (Entity Identity) and Check B (Account Ownership)
5. Return applicable check IDs with evidence IDs from inspections

## Verification
Confirm attribute values and ensure correct check applicability based on the defined rules.

## Constraints / Guardrails
- Only valid for specified attribute values
- Does not handle checks with unknown dependencies

## Output
- check_id: applicable check identifiers
- evidence_id: from successful inspections
