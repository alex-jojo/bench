---
name: multi-select-pr05-r18
description: |
  Supplier Application Review Rules with Attribute-Based Check Applicability
---

# Supplier Application Review Rules

## Purpose
Evaluates supplier applications by inspecting required checks based on attribute values and policy rules

## When to Use
- When reviewing supplier applications for compliance
- When determining which checks to execute based on application attributes

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable checks list]
2. For each applicable check from the shared skill:
   - Inspect required documents/verifications
   - Record findings and evidence IDs
3. Evaluate all findings:
   - If any defective material found, use request_changes
   - If all pass, submit approve decision
4. Handle unresolved cases like Check A separately

## Verification
- Confirm checks are selected via the reusable skill
- Ensure all findings are properly documented
- Validate decision matches inspection outcomes

## Constraints / Guardrails
- Relies on the shared skill for applicability determination
- Maintains original policy constraints
- Handles edge cases like Check A separately

## Output
- List of applicable checks with evidence IDs
- Final decision (approve/request_changes)
