---
name: multi-select-pr04-r04
description: |
  Supplier Application Review Rules with Entity Identity Check
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications based on predefined applicability rules and attribute conditions, starting with mandatory entity identity verification.

## When to Use
When reviewing supplier applications that require conditional checks for account ownership, settlement documents, data processing terms, and onsite staff credentials.

## Inputs / Expected Context
- Application attributes: `onsite_service`, `settlement_channel`, `data_access`, `supplier_tier`
- Credential verification records
- Platform payment authorization details

## Workflow
1. [reuse skill: check-entity-identity | when: Always required | provides: Entity identity verification]
2. Perform **Check B (Account ownership)** if `onsite_service` is `true`
3. Perform **Check E (Data processing terms)** if `data_access` is `anonymous` or `personal`
4. Perform **Check C (Direct settlement documents)** if `settlement_channel` is `platform` (contrary to initial observation)
5. Collect findings and evidence IDs from all applicable checks
6. Submit report with `request_changes` if any defective findings are detected

## Verification
Confirm all required checks are executed based on attribute conditions. Validate that entity identity verification is always performed as a prerequisite.

## Constraints / Guardrails
- Must inspect all required checks regardless of intermediate findings
- Check C applicability condition remains ambiguous and requires further validation
- Check B and E may involve additional attributes not fully tested in current examples

## Output
Report with findings, evidence IDs, and decision (approve/request_changes) based on all applicable checks
