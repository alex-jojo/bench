---
name: supplier-review-policy-based-on-public-attributes
description: |
  Abstract methodology for determining supplier application check applicability based on public attributes
---

# Supplier Review Policy Based on Public Attributes

## Purpose
Define a standardized process for evaluating supplier application checks (A-F) by mapping each check to specific combinations of public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Establishes rules for inspection, reporting, and decision-making based on attribute values.

## When to Use
Apply when reviewing supplier applications where checks must be conditionally applied based on the five public attributes. Used to determine which checks to inspect, compile findings, and make approval decisions.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Inspection tool access (inspect() and submit_report())
- Historical trajectory data for pattern recognition

## Workflow
1. **Attribute Identification**: Extract the five public attributes from the application.
2. **Check Applicability Mapping**: 
   - Map each check (A-F) to its attribute conditions using observed patterns:
     - Check C: settlement_channel == "direct"
     - Check D: settlement_channel == "platform"
     - Check E: data_access != "none"
     - Check F: onsite_service == "true"
     - Check A/B: unresolved (may depend on supplier_tier or other attributes)
3. **Conditional Inspection**: Use `inspect()` for checks matching attribute conditions.
4. **Findings Compilation**: Collect findings and evidence IDs from inspections.
5. **Decision Logic**: 
   - `approve` if all applicable checks are consistent
   - `request_changes` if any finding is defective
6. **Report Submission**: Use `submit_report()` with all applicable checks and decision.

## Verification
- Confirm check applicability aligns with attribute conditions (e.g., Check C only when settlement_channel is direct)
- Ensure all applicable checks are inspected and included in the report
- Validate decision logic against findings (defective findings trigger request_changes)

## Constraints / Guardrails
- Each check depends on at most two public attributes
- Single-trajectory examples cannot confirm universal rules (e.g., Check A/B dependencies remain unresolved)
- Unobserved attribute combinations require further validation
- No attribute (e.g., supplier_name) is directly used in check conditions

## Output
- Structured report with:
  - All applicable checks (with finding and evidence_id)
  - Decision: "approve" or "request_changes"
  - Compliance with attribute-based check applicability rules
