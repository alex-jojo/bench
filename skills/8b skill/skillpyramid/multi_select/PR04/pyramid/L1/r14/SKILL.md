---
name: multi-select-pr04-r14
description: |
  Supplier Review Applicability Rules with Entity Identity Check
---

# Supplier Review Applicability Rules with Entity Identity Check

## Purpose
Apply conditional checks to determine supplier application eligibility after verifying entity identity through a delegated atomic skill.

## When to Use
When reviewing supplier applications requiring verification of entity identity, account ownership, settlement documentation, payment authorization, data processing terms, and onsite staff credentials.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_channel, settlement_region, data_access, onsite_service
- Credential records for entity verification
- Verification evidence from inspection tools

## Workflow
1. [reuse skill: check-entity-identity | when: Always required | provides: Verify applicant's name matches credential]
2. Check B: Account Ownership - Required when `supplier_tier` is **premium**
3. Check C: Direct Settlement Documents - Required when `settlement_channel` is **direct**
4. Check D: Platform Payment Authorization - Required when `settlement_channel` is **platform**
5. Check E: Data Processing Terms - Required when `data_access` is **personal**
6. Check F: Onsite Staff Credentials - Required when `onsite_service` is **true**

## Verification
Confirm all required checks are executed based on attribute conditions. Validate findings against evidence IDs from inspections.

## Constraints / Guardrails
- Entity identity check is mandatory for all applications
- Conditional checks depend only on specified attributes
- No attribute dependencies between checks (B-F)
- Defective findings require `request_changes` decision

## Output
Report with applicable checks, findings, evidence IDs, and final decision (approve/request_changes)
