---
name: multi-select-pr07-r03
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on application attributes while reusing mandatory entity verification checks.

## When to Use
- For supplier application reviews
- When evaluating conditional checks (C-F) after mandatory checks (A/B)
- When entity verification is required as a prerequisite

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, onsite_service
- Applicant name, credential name, entity ID, account owner entity ID

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: mandatory checks A and B]
2. Inspect checks based on attributes:
   - If `settlement_channel == "direct"`, inspect **Check C**
   - If `settlement_channel == "platform"`, inspect **Check D**
   - If `data_access == "personal"`, inspect **Check E**
   - If `onsite_service == true`, inspect **Check F**
3. Submit report with all applicable checks:
   - Include findings from always-required-checks and attribute-based checks
   - Use `request_changes` if any check has defective findings
   - Final decision: `approve` if no defects, else `request_changes`

## Verification
- Confirm mandatory checks (A/B) are handled by reused skill
- Ensure attribute-based checks (C-F) are applied correctly
- Validate decision logic incorporates all check results

## Constraints / Guardrails
- **Mandatory Reuse**: Always execute always-required-checks first
- **Attribute Dependency**: Only apply checks C-F based on their specific conditions
- **Order Dependency**: Mandatory checks must precede conditional checks

## Output
- `check_id`: "A", "B", "C", "D", "E", or "F" as applicable
- `finding`: From inspect calls (e.g., "consistent", "mismatch", "valid", "invalid")
- `evidence_id`: From inspect calls
- `decision`: "approve" or "request_changes"
