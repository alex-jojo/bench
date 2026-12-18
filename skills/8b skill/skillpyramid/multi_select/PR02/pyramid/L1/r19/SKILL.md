---
name: check-applicability-rules-reuse
description: |
  Reusable skill for determining check applicability based on attribute combinations
---

# Check Applicability Rules Reuse

## Purpose
Delegate check applicability determination to a shared lower-level skill based on attribute combinations.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations exist | provides: applicability determination]

1. **Check Applicability**:  
   - Use the shared skill to evaluate which checks are required based on attribute combinations.  
   - Follow the workflow and constraints from the referenced skill.

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.

## Verification
- Confirm all applicable checks are inspected and reported through the referenced skill.  
- Validate findings against attribute-dependent rules defined in the shared skill.

## Constraints / Guardrails
- Must reference the `attribute-based-check-conditions` skill for applicability determination.  
- Each check depends on **at most two attributes** as defined in the shared skill.  
- **Always inspect** checks with unconditional applicability (e.g., Check A) as specified.  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
