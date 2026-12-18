---
name: multi-select-pr07-r07
description: |
  Supplier application review with mandatory entity checks
---

# Supplier Application Review (R07)

## Purpose
Review supplier applications by first verifying entity identity and account ownership, then evaluating conditional checks based on application attributes.

## When to Use
- For supplier applications requiring mandatory entity verification
- When entity-based checks must precede attribute-dependent evaluations
- For applications with conditional requirements (settlement_channel, onsite_service)

## Inputs / Expected Context
- Application ID
- Applicant name and credential name
- Applicant entity ID and account owner entity ID
- Settlement_channel, onsite_service, supplier_tier, data_access attributes

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: mandatory checks A and B]
   - Inspect Check A (Entity Identity) using `inspect(application_id, "A")`
   - Inspect Check B (Account Ownership) using `inspect(application_id, "B")`
   - Use findings from always-required-checks for decision making

2. For conditional checks:
   - If `settlement_channel: platform` → inspect **D** (Platform Payment Authorization)
   - If `onsite_service: true` → inspect **F** (Onsite Staff Credentials)
   - If `supplier_tier: standard` → inspect **B** (already handled) and **A** (already handled)

3. Submit report:
   - Use `request_changes` if any check has a defective finding
   - Include only applicable checks (D, F) based on attribute conditions

## Verification
- Confirm mandatory checks (A/B) are always executed
- Validate conditional checks (D/F) are only performed when attributes match criteria
- Ensure findings from always-required-checks drive the decision

## Constraints / Guardrails
- **Mandatory**: Always execute checks A and B first
- **Attribute Independence**: Conditional checks (D/F) are attribute-driven but follow policy limits
- **Order Dependency**: Mandatory checks must precede conditional evaluations

## Output
- `check_id`: "A", "B", "D", or "F" as applicable
- `finding`: From inspect calls (e.g., "consistent", "mismatch", "valid", "defective")
- `evidence_id`: From inspect calls
- `decision`: "approve" or "request_changes"
