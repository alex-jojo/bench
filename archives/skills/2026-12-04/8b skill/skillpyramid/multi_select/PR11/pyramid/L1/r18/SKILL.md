---
name: multi-select-pr11-r18
description: |
  Supplier Application Review Rules with Attribute-Based Applicability
---

## Purpose
Evaluate check applicability using attribute combinations and delegate to reusable logic for consistent supplier application reviews.

## When to Use
- When determining check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. [reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability | provides: check applicability rules]

## Verification
- Confirm applicability rules align with attribute combinations from the reused skill
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Delegates applicability logic to reusable skill
- Maintains original workflow for mandatory checks
- No attribute dependencies beyond those documented in the reused skill

## Output
- Applicable check IDs with reward status from the reused skill
- Evidence IDs from successful inspections
