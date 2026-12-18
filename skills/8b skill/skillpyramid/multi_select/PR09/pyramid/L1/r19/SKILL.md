---
name: multi-select-pr09-r19
description: |
  Supplier Application Review Rules with Reused Entity Verification
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications using standardized entity verification procedures.

## When to Use
For all supplier application reviews when entity identity and account ownership verification is required.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID
- Supplier tier
- Settlement channel
- Data access type
- Onsite service status

## Workflow
[reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: core identity and ownership checks]
1. Execute Check C if settlement_channel is direct
2. Execute Check D if settlement_channel is platform and data_access is personal
3. Execute Check E if data_access is personal
4. Execute Check F if onsite_service is true
5. Collect findings and evidence IDs for all applicable checks
6. Submit report with findings and decision

## Verification
Confirm entity verification checks are completed before proceeding to other checks. Validate that all applicable checks are executed based on attributes.

## Constraints / Guardrails
- Entity verification checks (A and B) are always required
- Other checks depend on specific attribute combinations
- Must follow the inspection order for proper validation

## Output
Comprehensive review findings including entity verification results and other applicable check outcomes
