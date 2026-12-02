---
name: multi-select-pr08-r14
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules with Reuse

## Purpose
Determines which checks (C, D, B, E, F) are applicable based on application attributes while reusing the settlement-channel-check-applicability skill for channel-specific checks.

## When to Use
Use this skill when evaluating supplier applications with attributes that determine check applicability, including settlement_channel, supplier_tier, and other relevant attributes.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform" (determines applicability of checks C/D)
- supplier_tier: "standard" or "premium" (determines applicability of check B)
- Other attributes as needed for checks E and F

## Workflow
1. **Check Applicability**:
   - For settlement_channel: delegate to [reuse skill: settlement-channel-check-applicability | when: settlement_channel == "direct" or "platform" | provides: check applicability for C/D]
   - For supplier_tier: inspect Check B if tier is "premium"
   - For other attributes: defer to additional data (settlement_region, data_access, onsite_service)

2. **Handle Other Checks**:
   - If check E (Data processing terms) is applicable, verify purpose limitations, access controls, and deletion terms
   - If check F (Onsite staff credentials) is applicable, validate staff credentials and employer verification

3. **Submit Report**:
   - Include only applicable checks with their findings and evidence IDs
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`

## Verification
Confirm that:
- The correct checks are applied based on attributes
- Reuse references are properly triggered for settlement_channel
- All applicable checks are included in the final report

## Constraints / Guardrails
- Only valid for settlement_channel values of "direct" or "platform"
- Requires complete attribute data for proper evaluation
- Does not handle checks E and F without additional data

## Output
- check_id: "C", "D", "B", "E", or "F" based on applicability
- finding: result of inspection (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
