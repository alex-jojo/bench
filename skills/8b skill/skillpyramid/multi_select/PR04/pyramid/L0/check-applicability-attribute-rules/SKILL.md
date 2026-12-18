---
name: check-applicability-attribute-rules
description: |
  Determine check applicability based on public attributes (settlement_channel, data_access, supplier_tier, etc.)
---

# Check Applicability Based on Attributes

## Purpose
Determine which checks are applicable based on public attributes like settlement_channel, data_access, and supplier_tier.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. **Check C (Direct settlement documents)**: Apply if `settlement_channel == "direct"`.
2. **Check E (Data processing terms)**: Apply if `data_access == "personal"`.
3. **Check B (Account ownership)**: Apply if `supplier_tier == "premium"`.
4. **Check D (Platform payment authorization)**: Apply if `settlement_channel == "platform"`.
5. **Check F (Onsite staff credentials)**: Apply if `onsite_service == true`.
6. **Check A (Entity identity)**: Always apply (no attribute dependency observed).

## Verification
- Confirm attribute values match defined conditions
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules

## Constraints / Guardrails
- Each check depends on at most two attributes
- No attribute dependencies for Check A
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check

[reuse skill: check-applicability-attribute-rules | when: attribute-based applicability evaluation | provides: attribute-driven check selection]
