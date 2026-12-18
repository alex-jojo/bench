---
name: attribute-based-check-applicability
description: |
  Evaluates check applicability based on combinations of five public attributes
---

# Attribute-Based Check Applicability

## Purpose
Determines which checks are applicable based on supplier application attributes using predefined conditions

## When to Use
- When assessing check requirements for a supplier application
- When determining inspection scope according to policy constraints

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Extract Attributes**: Identify the five public attributes from the application
2. **Evaluate Conditions**:
   - Check A: data_access == "none"
   - Check B: supplier_tier == "premium"
   - Check C: settlement_channel == "direct"
   - Check D: settlement_channel == "platform"
   - Check E: data_access == "personal"
   - Check F: onsite_service == true
3. **Select Applicable Checks**: Compile list of checks matching any condition
4. **Prepare Findings**: Gather evidence IDs for all applicable checks

## Verification
- Confirm checks are selected based on attribute combinations
- Ensure no conditions outside the five public attributes are used

## Constraints / Guardrails
- Only uses settlement_channel, data_access, supplier_tier, onsite_service, and settlement_region
- No task-specific logic or workflow modifications
- Follows two-attribute maximum dependency policy per check

## Output
- Array of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
