---
name: multi-select-pr09-r12
description: |
  Supplier Application Check Applicability Rules (attribute-based checks)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications based on attribute combinations after completing mandatory entity verification.

## When to Use
When evaluating supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier, after completing entity verification.

## Inputs / Expected Context
- Application ID
- Supplier attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
- Applicant's name, credential, and account owner's entity ID (from previous verification)

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: prerequisite completed | provides: entity verification]
2. Evaluate attributes to determine other applicable checks:
   - Apply Check C if settlement_channel is platform
   - Apply Check D if settlement_channel is platform
   - Apply Check E if data_access is personal
   - Apply Check F if onsite_service is true
3. Inspect each applicable check using inspect(application_id, check_id)
4. Submit findings and evidence IDs for all applicable checks

## Verification
Confirm entity verification is completed before attribute-dependent checks. Validate findings match evidence for all applicable checks.

## Constraints / Guardrails
- Requires entity verification (Checks A/B) as a prerequisite
- Other checks depend on specific attribute combinations
- Must complete entity checks before proceeding
- Cannot bypass entity verification

## Output
Evidence IDs and findings for all applicable checks, including shared entity verification results
