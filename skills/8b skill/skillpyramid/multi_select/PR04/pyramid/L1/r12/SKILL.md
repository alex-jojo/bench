---
name: multi-select-pr04-r12
description: |
  Supplier Application Review Rules with Check A Reuse
---

# Supplier Application Review Rules with Check A Reuse

## Purpose
Apply review rules for supplier applications, with mandatory entity identity verification as a shared prerequisite.

## When to Use
When reviewing supplier applications requiring entity identity verification and conditional checks for data processing, onsite staff, and settlement terms.

## Inputs / Expected Context
- Application attributes: settlement_channel, settlement_region, data_access, onsite_service, supplier_tier
- Credential information for entity verification
- Verification records for documents and authorization

## Workflow
1. [reuse skill: check-entity-identity | when: always | provides: entity identity verification]
2. For Check B: Verify account ownership if data_access = "personal" and supplier_tier = "premium"
3. For Check E: Verify data processing terms if data_access = "personal" and supplier_tier = "premium"
4. For Check F: Verify onsite staff credentials if onsite_service = true
5. For Check C: Verify direct settlement documents if settlement_channel = "direct"
6. For Check D: Verify platform payment authorization if settlement_channel = "platform"

## Verification
Confirm all mandatory checks (A) are completed, and conditional checks (B-F) are applied based on attribute combinations.

## Constraints / Guardrails
- Must inspect all mandatory checks (A) for every application
- Conditional checks (B-F) only apply when their attribute conditions are met
- Defective material in any check does not invalidate other applicable checks

## Output
Report with findings, evidence IDs, and decision (approve/request_changes) based on completed inspections
