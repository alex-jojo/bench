---
name: multi-select-pr05-r17
description: |
  Supplier Application Review with Attribute-Based Applicability Check
---

# Supplier Application Review Rules

## Purpose
Evaluates supplier applications by inspecting applicable checks and submitting review decisions based on attribute values

## When to Use
- When reviewing supplier applications for compliance
- When determining which checks to perform based on application attributes

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: applicable checks list]
2. For each applicable check from the reusable skill:
   - Inspect the check using the inspect tool
   - Record findings and evidence IDs
3. Analyze inspection results:
   - Use request_changes if any check has a defective finding
   - Use approve if all applicable checks pass
4. Submit final report with all findings and evidence IDs

## Verification
- Confirm checks are selected through the attribute-based applicability skill
- Ensure findings match inspection results
- Validate decision logic against findings

## Constraints / Guardrails
- Relies on attribute-based applicability skill for check selection
- Maintains task-specific decision logic
- Follows the policy of at most two attribute dependencies per check

## Output
- Report with applicable checks, findings, and evidence IDs
- Decision to approve or request changes based on inspection results
