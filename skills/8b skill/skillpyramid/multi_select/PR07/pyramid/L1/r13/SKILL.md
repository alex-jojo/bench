---
name: multi-select-pr07-r13
description: |
  Supplier Application Review Rules with Reused Entity Checks
---

# Supplier Application Review Rules

## Purpose
Review supplier applications by executing mandatory entity checks and conditional verification steps based on application attributes.

## When to Use
- For any supplier application review
- After initial application validation
- When entity verification is required before conditional checks

## Inputs / Expected Context
- Application ID
- Applicant name and credential name
- Applicant entity ID and account owner entity ID
- Settlement channel and region
- Data access type
- Onsite service status
- Supplier tier

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: entity identity and ownership validation]
2. If any mandatory check fails, request changes immediately
3. If settlement_channel == "direct":
   - Inspect Check C (Direct Settlement Documents)
4. If data_access == "anonymous":
   - Inspect Check D (Platform Payment Authorization)
5. If onsite_service == true:
   - Inspect Check F (Onsite Staff Credentials)
6. Inspect Check E (Data Processing Terms) unconditionally
7. Compile findings and submit report with appropriate decision

## Verification
- Confirm mandatory checks are executed before conditional checks
- Validate that conditional checks align with attribute values
- Ensure findings from reused skill are properly integrated

## Constraints / Guardrails
- **Mandatory Reuse**: Always-required checks must be executed first
- **Conditional Logic**: Other checks depend on specific attribute values
- **Defect Handling**: Request changes if any mandatory check fails
- **Order Dependency**: Conditional checks require prior entity validation

## Output
- check_id: "A", "B", "C", "D", "E", "F" as applicable
- finding: From inspect calls (e.g., "consistent", "mismatch", "valid", "defective")
- evidence_id: From inspect calls
- decision: "approve" if all mandatory checks pass, else "request_changes"
