---
name: multi-select-pr04-r20
description: |
  Supplier Application Review Rules with Entity Identity Check
---

# Supplier Application Review Rules with Entity Identity Check

## Purpose
Apply review rules to supplier applications, starting with mandatory entity identity verification.

## When to Use
When reviewing supplier applications with mandatory entity identity checks (Check A) and conditional checks (B-F) based on attributes.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Credential verification records
- Document validation materials

## Workflow
1. [reuse skill: check-entity-identity | when: Check A | provides: Entity Identity Verification]
2. Evaluate conditional checks based on attributes:
   - Check C (Direct settlement documents) if settlement_channel == "platform"
   - Check D (Platform payment authorization) if settlement_channel == "platform"
   - Check E (Data processing terms) if data_access == "anonymous" or "personal"
   - Check F (Onsite staff credentials) if onsite_service == true
3. Inspect all applicable checks in parallel
4. Submit report with findings and evidence IDs

## Verification
Confirm entity identity match (Check A) and validate conditional checks against attribute values. Use findings to determine approval or changes.

## Constraints / Guardrails
- Check A is always required
- Conditional checks (C-F) depend on specific attribute values
- Check B requires separate inspection due to unresolved dependencies
- Defective material in any check requires request_changes

## Output
Report with applicable checks, findings, evidence IDs, and decision (approve/request_changes)
