---
name: supplier-review-check-applicability-policy
description: |
  Abstract pattern for determining supplier review check applicability based on public attributes
---

# Supplier Review Check Applicability Policy

## Purpose
Define the hierarchical schema for evaluating which supplier application checks (A-F) are conditionally required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## When to Use
When reviewing supplier applications to determine which checks must be performed based on the application's public attributes.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Available checks: A-F with defined conditional requirements
- Inspection tool access for each check

## Workflow
1. **Attribute Evaluation**: 
   - Identify which public attributes are present in the application
   - Map attributes to their associated checks using conditional rules (e.g., settlement_channel=direct → check C)

2. **Check Selection**:
   - For each check, determine if its conditions are met by the application's attributes
   - Use the inspect tool for checks with attribute-based requirements (e.g., check C if settlement_channel=direct)

3. **Evidence Collection**:
   - Record findings and evidence IDs from each inspection
   - Maintain separate entries for each applicable check

4. **Report Compilation**:
   - Include only checks with confirmed applicability (reward=1)
   - Use `request_changes` if any applicable check has a defective finding
   - Submit final report with findings and decision

## Verification
- Confirm all applicable checks are included in the report
- Validate that checks with attribute conditions were only performed when their requirements were met
- Ensure decision logic correctly uses `request_changes` for defective findings

## Constraints / Guardrails
- Each check may depend on at most two public attributes
- Single examples cannot confirm universal rules (e.g., check A/B may require additional validation)
- Avoid assuming attribute dependencies based on check names (e.g., data_access ≠ check E requirement)
- Maintain separate entries for each check in the report

## Output
- Structured report object with:
  - Array of check objects containing check_id, finding, and evidence_id
  - Decision field ("approve" or "request_changes")
  - Only applicable checks included in the report
