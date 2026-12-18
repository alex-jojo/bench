---
name: multi-select-pr07-r16
description: |
  Supplier Review Applicability Rules with Reused Mandatory Checks
---

## Purpose
Determine applicable checks for supplier applications using reusable mandatory checks and attribute-based conditional checks.

## When to Use
- For supplier applications requiring review
- When entity verification is mandatory
- For conditional checks based on settlement_channel, onsite_service, and data_access

## Inputs / Expected Context
- Application ID
- settlement_region, settlement_channel, onsite_service, data_access, supplier_tier
- Applicant name, credential name, entity ID, account owner entity ID

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: mandatory checks A and B]
2. Inspect conditional checks based on attributes:
   - Use `settlement_channel == "direct"` to trigger Check C
   - Use `onsite_service == true` to trigger Check F
   - Use `data_access == "personal"` to trigger Check E
3. Submit findings with evidence IDs from all applicable checks
4. Use `request_changes` if any finding is defective

## Verification
- Confirm mandatory checks A and B are always executed
- Validate conditional checks match attribute criteria
- Ensure all findings are properly documented with evidence

## Constraints / Guardrails
- **Mandatory Checks**: Always execute A and B regardless of attributes
- **Attribute Dependency**: Conditional checks (C-F) depend on specific attributes
- **Order Dependency**: Mandatory checks must precede conditional checks

## Output
- `check_id`: "A", "B", "C", "E", or "F" (based on attributes)
- `finding`: "consistent" or "mismatch" (for A/B) / "valid" or "invalid" (for C/F)
- `evidence_id`: From inspect calls
- `decision`: "approve" or "request_changes"
