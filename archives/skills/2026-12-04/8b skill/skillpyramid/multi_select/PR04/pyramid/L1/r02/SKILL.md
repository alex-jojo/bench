---
name: multi-select-pr04-r02
description: |
  Perform supplier application review with conditional checks based on attributes after mandatory entity identity verification
---

# Supplier Application Review with Conditional Checks

## Purpose
Conduct supplier application review after mandatory entity identity verification, then apply conditional checks based on supplier attributes.

## When to Use
When reviewing supplier applications that require entity identity verification as a mandatory prerequisite, with additional checks based on supplier tier, settlement channel, data access, and onsite service attributes.

## Inputs / Expected Context
- Application ID
- Supplier attributes: supplier_tier, settlement_channel, data_access, onsite_service
- Credential information for entity identity verification

## Workflow
1. [reuse skill: check-entity-identity | when: entity identity verification required | provides: entity match confirmation]
2. Evaluate applicability of other checks based on attributes:
   - Check B (Account ownership) if supplier_tier == "premium"
   - Check C (Direct settlement documents) if settlement_channel == "direct"
   - Check D (Platform payment authorization) if settlement_channel == "platform"
   - Check E (Data processing terms) if data_access != "none"
   - Check F (Onsite staff credentials) if onsite_service == true
3. Inspect all applicable checks in any order
4. Submit report with findings and evidence IDs for applicable checks

## Verification
Confirm all mandatory checks (including entity identity verification) are completed. Use request_changes if any applicable check has a defective finding.

## Constraints / Guardrails
- Always include entity identity verification
- Conditional checks depend on specific attributes
- Defective material does not affect applicability determination
- Must inspect all applicable checks before submission

## Output
Report with findings and evidence IDs for all applicable checks, decision (approve/request_changes)
