---
name: multi-select-pr11-r02
description: |
  Supplier Application Review with Applicability Check Reuse
---

# Supplier Application Review with Applicability Check Reuse

## Purpose
Evaluate supplier applications by delegating applicability checks to a shared atomic skill, then inspecting applicable checks based on attribute combinations.

## When to Use
- When reviewing supplier applications with attributes like settlement_channel, data_access, and onsite_service
- When applying checks A-F with attribute-based applicability rules

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check IDs (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute combinations | provides: applicability decisions]
1. For each applicable check from the shared skill's output:
   - Inspect the check in any order
   - Collect findings and evidence IDs
2. Submit a report with all applicable checks, using findings from inspections
3. Use `request_changes` if any defective findings are detected

## Verification
- Confirm applicability decisions match shared skill's logic
- Validate inspection findings against historical trajectories
- Ensure report includes exactly one entry per applicable check

## Constraints / Guardrails
- Relies on fixed rules from shared skill for applicability
- No attribute dependencies beyond those defined in the shared skill
- Must inspect all applicable checks before submission

## Output
- Report with applicable check IDs, findings, and evidence IDs
- Decision: approve or request_changes based on findings
