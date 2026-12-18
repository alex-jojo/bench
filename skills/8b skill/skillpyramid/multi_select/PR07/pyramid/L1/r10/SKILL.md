---
name: multi-select-pr07-r10
description: |
  Supplier Application Check Applicability Rules with shared checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications using shared entity verification and task-specific rules.

## When to Use
- For new supplier applications
- When evaluating check applicability
- After verifying entity identity and account ownership

## Inputs / Expected Context
- Application ID
- Supplier name and credential name
- Applicant entity ID and account owner entity ID
- Settlement region, channel, data access, and onsite service attributes

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: mandatory checks A and B]
2. Inspect Check E (Data Processing Terms) if data_access = "personal"
3. Inspect conditional checks (C, D, F) based on attributes:
   - Check C if settlement_channel = "direct"
   - Check D if settlement_channel = "platform"
   - Check F if onsite_service = "true"
4. Submit report with all applicable checks, findings, and evidence IDs
5. Use "approve" if all findings are consistent; otherwise, request changes

## Verification
- Confirm entity verification via shared skill
- Validate conditional checks against attribute values
- Ensure all applicable checks are included in the report

## Constraints / Guardrails
- **Mandatory**: Always execute shared checks (A and B) first
- **Attribute Dependency**: Conditional checks depend on specific attributes
- **Order-Dependent**: Shared checks must precede conditional evaluations

## Output
- `check_id`: "A", "B", and conditional checks as applicable
- `finding`: "consistent" or "mismatch" for shared checks
- `evidence_id`: From inspect calls
- `decision`: "approve" or "request_changes"
