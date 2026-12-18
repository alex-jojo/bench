---
name: multi-select-pr07-r12
description: |
  Supplier Application Review Rules with Reused Mandatory Checks
---

# Supplier Application Review Rules

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations.

## When to Use
- For supplier applications requiring conditional checks
- After verifying entity identity and account ownership
- When settlement_channel, onsite_service, or data_access attributes are present

## Inputs / Expected Context
- Application ID
- settlement_channel (direct/platform)
- onsite_service (true/false)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- Applicant name and credential
- Applicant entity ID and account owner entity ID

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: A and B]
2. Inspect conditional checks based on attributes:
   - Check C (Direct settlement documents) if settlement_channel is "direct"
   - Check F (Onsite staff credentials) if onsite_service is "true"
   - Check E (Data processing terms) if data_access is "personal"
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Verification
- Confirm mandatory checks (A and B) are executed first
- Validate conditional checks match attribute values
- Ensure all findings are properly documented with evidence IDs

## Constraints / Guardrails
- **Mandatory Reuse**: Always execute A and B through shared skill
- **Attribute Dependency**: Conditional checks remain attribute-specific
- **Order Requirement**: Mandatory checks must precede conditional evaluations
- **No Attribute Conflicts**: Maintains original logic for attribute-based checks

## Output
- check_id: "A", "B", "C", "E", or "F" (based on attributes)
- finding: "consistent" or "mismatch"
- evidence_id: From inspect calls
- decision: "approve" or "request_changes"
