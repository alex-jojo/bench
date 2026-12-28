---
name: supplier-check-applicability-rules
description: |
  Standardized method to map supplier application attributes to applicable checks, ensuring consistent evaluation across different supplier applications.
---

# Supplier Check Applicability Rules

## Purpose
Provides a standardized method to map supplier application attributes to applicable checks, ensuring consistent evaluation across different supplier applications.

## When to Use
- When determining which checks (A-F) apply to a supplier application
- When evaluating applicability based on public attributes
- When needing to delegate check applicability logic to a shared component

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
1. [reuse skill: supplier-check-applicability-rules | when: evaluating check applicability | provides: mapping of checks to attributes]
2. Apply rules based on attribute combinations:
   - Check A: Always required (entity identity)
   - Check B: Required when supplier_tier is standard
   - Check C: Required when settlement_channel is direct
   - Check D: Required when settlement_channel is platform
   - Check E: Required when data_access is not none
   - Check F: Required when onsite_service is true
3. Return applicable checks with findings and evidence IDs

## Verification
- Confirm checks are applied based on attribute combinations
- Validate that no check is applied when it should not be
- Ensure consistent findings across similar attribute combinations

## Constraints / Guardrails
- Each check depends on at most two attributes
- Always check all five attributes before determining applicability
- Handle edge cases where attributes are not explicitly tied to checks
- Preserve policy requirements for check applicability

## Output
Array of applicable checks with:
- check_id
- finding (consistent/defective)
- evidence_id
