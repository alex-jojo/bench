---
name: multi-select-pr08-r06
description: |
  Supplier Application Review Rules with Reused Mandatory Checks
---

# Supplier Application Review Rules

## Purpose
Provides a structured approach to reviewing supplier applications by reusing mandatory checks for entity identity and account ownership, while handling conditional checks for data processing terms and platform authorization.

## When to Use
- When reviewing supplier applications with mandatory checks for entity identity (A) and account ownership (B)
- When evaluating conditional checks for data processing terms (E) and platform payment authorization (D)
- Always required for all applications, with conditional checks based on attributes

## Inputs / Expected Context
- Application ID
- Applicant's name, credential, entity ID, and account owner's entity ID
- Settlement region, settlement channel, data access, and supplier tier attributes

## Workflow
1. [reuse skill: always-required-checks-a-b | when: mandatory identity and ownership verification | provides: entity identity (A) and account ownership (B) checks]
2. Inspect **Check E (Data processing terms)** if `data_access == "anonymous"` or `supplier_tier == "premium"`.
3. Inspect **Check D (Platform payment authorization)** if `settlement_channel == "platform"`.
4. Submit a report with findings from all applicable checks:
   - Use `request_changes` if any defective findings (e.g., mismatched entity IDs or incomplete terms)
   - Use `approve` if all findings are consistent

## Verification
- Confirm mandatory checks (A and B) are inspected and have valid findings
- Ensure conditional checks (E and D) are applied based on attribute values
- Validate decision logic aligns with findings from all checks

## Constraints / Guardrails
- **Always Required**: Checks A and B are mandatory for all applications
- **Conditional Checks**: E and D depend on specific attribute values
- **Material Quality**: Defective findings in mandatory checks require `request_changes` but do not invalidate their requirement

## Output
- Findings from mandatory checks (A and B) with evidence IDs from the reused skill
- Findings from conditional checks (E and D) with evidence IDs from inspections
- Decision: `approve` or `request_changes` based on all findings
