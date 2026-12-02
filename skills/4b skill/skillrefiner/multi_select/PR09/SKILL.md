---
name: pr09-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Check applicability rules
- Check A: Apply if supplier_tier is standard or premium
- Check B: Apply if data_access is not none and onsite_service is true
- Check C: Apply if settlement_channel is platform and document_validity is true
- Check D: Apply if settlement_region is overseas and payment_authorization is verified
- Check E: Apply if data_access is personal and deletion_terms is present

### Validation guardrails
- All checks must be validated against exact attribute conditions before inspection
- Submit report only after completing all applicable checks
- Each check must be inspected exactly once per application

