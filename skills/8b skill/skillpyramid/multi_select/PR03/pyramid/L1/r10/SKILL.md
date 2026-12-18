---
name: multi-select-pr03-r10
description: |
  Provisional Skill: Supplier Review Check Applicability Rules with Check A Reuse
---

# Provisional Skill: Supplier Review Check Applicability Rules with Check A Reuse

## Purpose
Determine applicable checks for supplier applications using attribute-based rules and delegate entity identity verification to a shared atomic skill.

## When to Use
When evaluating supplier applications, use attribute combinations to trigger specific checks. Always require entity identity verification as a prerequisite.

## Inputs / Expected Context
- Application attributes: `data_access`, `supplier_tier`, `onsite_service`, `settlement_channel`, `settlement_region`
- Entity verification record containing applicant name and credential name

## Workflow
1. [reuse skill: check-a-entity-identity | when: Always required for all supplier applications | provides: Verify applicant's name matches credential name]
2. Evaluate other checks based on attribute combinations:
   - Check E: If `data_access` = "anonymous" and `supplier_tier` = "premium"
   - Check B: If `applicant_entity_id` matches `account_owner_entity_id`
   - Check F: If `onsite_service` = true
   - Check C/D: If `settlement_channel` = "direct" or "platform" (requires additional observations)
3. For each applicable check, inspect material facts and record findings
4. Submit report with all applicable checks and evidence IDs

## Verification
Confirm:
- Entity identity verification is always completed first
- Attribute-based checks are triggered correctly
- All findings are properly documented with evidence IDs

## Constraints / Guardrails
- Must always execute Check A before any other checks
- Attribute-based rules are independent of material quality
- Cannot skip Check A under any circumstances
- Check C and D applicability requires additional observations

## Output
- Applicability determination for all checks
- Findings and evidence IDs for each inspected check
- Final decision: approve or request_changes
