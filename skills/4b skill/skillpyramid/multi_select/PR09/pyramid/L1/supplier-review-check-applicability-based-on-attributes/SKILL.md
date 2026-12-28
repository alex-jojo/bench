---
name: supplier-review-check-applicability-based-on-attributes
description: |
  High-level skill for determining which supplier review checks apply based on public attributes.
---

# Supplier Review Check Applicability Based on Attributes

## Purpose
A high-level framework for evaluating supplier applications by applying checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## When to Use
- When assessing supplier applications to determine which review checks (A–F) are applicable.
- When applying the fixed review policy that requires checks to depend on at most two attributes.

## Inputs / Expected Context
- Five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
- List of checks (A–F) to evaluate.
- The fixed review policy (checks depend on at most two attributes).

## Workflow
1. For each check (A–F), determine applicability based on the five public attributes.
2. Apply the check if it meets the attribute-based condition.
3. Collect findings and evidence IDs from successful inspections.
4. Submit a report with applicable checks, their findings, and evidence IDs.
5. Use `approve` if all applicable checks are consistent, or `request_changes` if any check shows a defect.

## Verification
- Ensure all applicable checks are evaluated based on the five public attributes.
- Confirm that each check depends on at most two attributes as per the fixed policy.

## Constraints / Guardrails
- Checks must depend on at most two of the five public attributes.
- The fixed review policy must be strictly followed.
- Unresolved cases require further evidence or policy clarification.

## Output
A report containing:
- A list of applicable checks (A–F) with their findings and evidence IDs.
- A decision: `approve` or `request_changes` based on the findings.
