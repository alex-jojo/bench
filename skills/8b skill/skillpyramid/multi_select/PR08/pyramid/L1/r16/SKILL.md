---
name: multi-select-pr08-r16
description: |
  Supplier Application Review Rules with Reused Mandatory Checks
---

# Supplier Application Review Rules

## Purpose
Provides a structured approach to reviewing supplier applications by applying conditional checks based on application attributes, delegating mandatory checks for entity identity and account ownership to a reusable skill.

## When to Use
- When evaluating supplier applications with attributes like settlement_channel, data_access, and onsite_service
- When requiring conditional checks for direct settlement documents, platform authorization, data processing terms, and onsite staff credentials
- Always requires mandatory checks for entity identity (A) and account ownership (B) through delegated operations

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID
- Settlement_channel, settlement_region, data_access, onsite_service, and supplier_tier attributes

## Workflow
1. [reuse skill: always-required-checks-a-b | when: verifying entity identity and account ownership | provides: mandatory checks A and B]
2. Use `inspect(application_id, "C")` if `settlement_channel == "direct"` to verify direct settlement documents
3. Use `inspect(application_id, "D")` if `settlement_channel == "platform"` to verify platform payment authorization
4. Use `inspect(application_id, "E")` if `data_access == "personal"` to verify data processing terms
5. Use `inspect(application_id, "F")` if `onsite_service == true` to verify onsite staff credentials
6. Submit findings with evidence IDs from successful inspections
7. Use `approve` if all applicable checks have consistent findings; otherwise, use `request_changes`

## Verification
- Confirm mandatory checks A and B are delegated to the reusable skill
- Ensure conditional checks (C, D, E, F) are applied based on attribute values
- Validate that all required inputs are provided for each check
- Confirm findings are properly documented with evidence IDs

## Constraints / Guardrails
- **Mandatory Checks**: Always require checks A and B through delegated operations
- **Conditional Checks**: Only apply checks C, D, E, and F based on specific attribute values
- **No Attribute Dependencies**: Mandatory checks (A and B) cannot be overridden by other attributes
- **Material Quality**: Defective findings in conditional checks require `request_changes` but do not affect mandatory check requirements

## Output
- Findings for all applicable checks with evidence IDs from successful inspections
- Decision: `approve` if all mandatory and conditional checks are consistent; otherwise, `request_changes`
