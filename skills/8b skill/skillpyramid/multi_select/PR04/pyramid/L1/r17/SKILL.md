---
name: multi-select-pr04-r17
description: |
  Review supplier application with entity verification and conditional checks
---

# Supplier Application Review with Entity Verification

## Purpose
Review supplier applications by verifying entity identity and applying conditional checks based on application attributes.

## When to Use
For all supplier applications requiring entity verification and conditional checks for account ownership, settlement documents, data processing, and onsite services.

## Inputs / Expected Context
- Application ID
- Settlement channel (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service status (true/false)
- Supplier tier (standard/premium)
- Applicant and account owner entity IDs

## Workflow
1. [reuse skill: check-entity-identity | when: always | provides: entity verification]
2. Inspect Check B (Account ownership) - Compare applicant_entity_id with account_owner_entity_id
3. If settlement_channel = "direct", inspect Check C (Direct settlement documents)
4. If data_access = "anonymous", inspect Check E (Data processing terms)
5. If onsite_service = true, inspect Check F (Onsite staff credentials)
6. Submit report with findings and evidence IDs
7. Use request_changes if any finding is defective

## Verification
Confirm entity identity match (Check A), account ownership consistency (Check B), and proper documentation for applicable checks (C, E, F).

## Constraints / Guardrails
- Always inspect Check A for entity verification
- Conditional checks (C, E, F) depend on specific attributes
- Defective findings require request_changes
- Check D (Platform payment authorization) remains untested and not included

## Output
Report with findings, evidence IDs, and decision (approve/request_changes)
