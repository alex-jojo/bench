---
name: supplier-review-policy-framework
description: |
  A hierarchical framework for supplier application review based on attribute-driven conditional checks.
---

# Supplier Review Policy Framework

## Purpose
Provide a structured approach for conditionally applying supplier application checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), collecting findings, and submitting reports.

## When to Use
When reviewing supplier applications that require attribute-based conditional checks, provisional rules, and hierarchical decision-making.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Inspection tool (inspect) and submission tool (submit_report)
- Historical trajectory data for provisional rule validation

## Workflow
1. **Identify Public Attributes**: Extract settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier from the application.
2. **Determine Applicable Checks**: 
   - Use attribute values to conditionally apply checks (e.g., Check C if settlement_channel=direct, Check E if data_access≠none).
   - Apply checks with unresolved dependencies (e.g., A/B) unless evidence rules them out.
3. **Conditional Inspection**: 
   - Use `inspect(application_id, check_id)` for each applicable check.
   - Collect findings and evidence IDs from inspections.
4. **Submit Report**: 
   - Include all applicable checks with findings and evidence IDs.
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings exist.
5. **Iterative Validation**: 
   - Use trajectory data to refine provisional rules and resolve unresolved dependencies.

## Verification
- Confirm that all applicable checks are inspected and included in the report.
- Ensure decisions align with finding consistency (approve for consistent, request_changes for defective).

## Constraints / Guardrails
- Single-example limitations: Provisional rules require validation across multiple trajectories.
- Attribute interactions: Some checks may depend on combinations of attributes (e.g., settlement_channel + settlement_region).
- Unresolved dependencies: Always inspect checks with unclear attribute rules until validated.

## Output
A structured report with findings, evidence IDs, and a decision (approve/request_changes) based on attribute-driven check applicability.
