# Supplier Application Review Framework

This skill provides a structured approach to reviewing supplier applications by determining applicable checks based on attributes and submitting findings.

## Purpose
Review the supplier application by identifying applicable checks based on attributes, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute relationships (settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect each applicable check using the inspect tool.
3. Compile findings and submit a report using submit_report.

## Retrieved Lessons
- Use attribute relationships to determine check applicability (settlement_channel, data_access, onsite_service, supplier_tier).
- Always inspect mandatory checks (A, E) even if other checks are not applicable.

## Execution Checklist
1. **Check Applicability**: 
   - Check D (Platform payment authorization) applies because settlement_channel is platform.
   - Check F (Onsite staff credentials) applies because onsite_service is true.
   - Check A (Entity identity) is always required.
   - Check C (Direct settlement documents) does not apply because settlement_channel is platform.
   - Check E (Data processing terms) does not apply because data_access is none.

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "D")` to verify platform payment authorization.
   - Call `inspect("P1", "F")` to verify onsite staff credentials.

3. **Submit Report**:
   - After inspecting all applicable checks, call `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.

## Cautions
- Ensure correct attribute relationships are used for check applicability.
- Verify findings from inspect calls before submitting the report.
- Reserve one call for submission to avoid budget exhaustion.

Current observations and environment feedback always override this skill.