---
name: multi-select-pr08-r17
description: |
  Supplier Review Applicability Rules with Reuse
---

# Supplier Review Applicability Rules with Reuse

## Purpose
Determines applicable checks for supplier reviews based on application attributes, delegating settlement-channel-specific checks to a shared skill.

## When to Use
Use this skill when evaluating supplier applications with attributes that determine check applicability, including `settlement_channel`, `data_access`, and `onsite_service`.

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")
- data_access: string ("none", "anonymous", or "personal")
- onsite_service: boolean (true or false)

## Workflow
1. **Check D (Platform Payment Authorization)**  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "platform" | provides: check D applicability]  
   - If applicable, inspect Check D and verify authorizing entity and signature verification.

2. **Check A (Entity Identity)**  
   - If `data_access == "none"`, inspect Check A and verify the applicant's name against credentials.

3. **Check B (Account Ownership)**  
   - If `onsite_service == true`, inspect Check B and verify the staff member's employer and credential validity.

4. **Check C (Direct Settlement Documents)**  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" | provides: check C applicability]  
   - If applicable, inspect Check C and verify document number, issuer verification, and validity.

5. **Checks E and F**  
   - Applicability depends on untested attributes (e.g., `settlement_region`, `supplier_tier`). No inspections were performed in this trajectory.

## Verification
Confirm that checks are applied based on the application's attributes. Validate that inspection results include proper findings and evidence IDs for applicable checks.

## Constraints / Guardrails
- Only valid for settlement_channel values of "direct" or "platform"
- Requires complete `data_access` and `onsite_service` attributes for proper evaluation
- Does not handle checks E and F due to unresolved applicability conditions

## Output
- check_id: "A", "B", "C", or "D" based on attribute values
- finding: result of inspection (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
