---
name: multi-select-pr04-r16
description: |
  Supplier application review with attribute-based applicability checks
---

# Supplier Application Review with Attribute-Based Applicability Checks

## Purpose
Determine applicable checks for supplier applications using attribute-based rules and execute inspections according to policy.

## When to Use
- When reviewing supplier applications with attribute-based applicability rules
- When determining check order and applicability based on public attributes

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region
- Application ID for inspection calls

## Workflow
1. [reuse skill: check-applicability-attribute-rules | when: attribute-based applicability | provides: check applicability rules]
2. Inspect **Check A (Entity Identity)** first as it is always required.
3. For remaining checks:
   - Inspect **Check B (Account Ownership)** if supplier_tier == "premium"
   - Inspect **Check E (Data Processing Terms)** if data_access == "personal"
   - Inspect **Check C (Direct settlement documents)** if settlement_channel == "direct"
   - Inspect **Check D (Platform payment authorization)** if settlement_channel == "platform"
   - Inspect **Check F (Onsite staff credentials)** if onsite_service == true
4. Submit report with all applicable checks, using findings and evidence IDs from inspections
5. Decide `approve` if all applicable checks are consistent; otherwise, use `request_changes`

## Verification
- Confirm attribute values match defined conditions
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from shared skill

## Constraints / Guardrails
- Delegates applicability determination to shared skill
- Maintains original inspection order and reporting logic
- No attribute dependencies for Check A

## Output
- List of applicable checks with evidence IDs
- Final decision: approve or request_changes
