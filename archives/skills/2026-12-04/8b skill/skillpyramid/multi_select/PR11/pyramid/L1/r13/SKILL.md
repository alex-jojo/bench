---
name: multi-select-pr11-r13
description: |
  Supplier Application Review Rules with Reused Applicability Logic
---

# Supplier Application Review Rules with Reused Applicability Logic

## Purpose
Determine applicable checks for supplier applications by delegating applicability logic to a shared skill.

## When to Use
- When evaluating check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. [reuse skill: check-applicability-attribute-combinations | when: attributes are available | provides: applicability rules]
2. Inspect applicable checks based on returned reward status:
   - For reward 1: Perform `inspect` with the check ID
   - For reward 0: Skip inspection
3. Submit report with all applicable checks and findings

## Verification
- Confirm applicability rules match the shared skill's documented logic
- Validate inspection outcomes against reward status

## Constraints / Guardrails
- Delegates applicability logic to the shared skill
- No attribute dependencies beyond those defined in the shared skill
- Maintains original inspection procedure while abstracting rules

## Output
- Applicable check IDs with reward status
- Evidence IDs from successful inspections
- Final decision (approve/request_changes)
