# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-driven checks and submit findings.

## Possible Strategies
1. Map supplier attributes to applicable checks (e.g., platform channel triggers check D).
2. Use the inspect tool for each applicable check.
3. Aggregate findings and submit a report with approve or request_changes.

## Retrieved Lessons
- multi-select-pr10-r02: Use attributes (data_access, settlement_channel) to determine check applicability.
- multi-select-pr10-r09: Submit reports only after inspecting all applicable checks.
- multi-select-pr10-r10: Use evidence IDs from inspections in the report.

## Execution Checklist
1. Identify applicable checks based on supplier attributes:
   - **Check A** (Entity identity): Always required (supplier_tier is premium).
   - **Check B** (Account ownership): Always required (supplier_tier is premium).
   - **Check D** (Platform payment authorization): Required if settlement_channel is platform.
   - **Check E** (Data processing terms): Required if data_access is personal.
   - **Check F** (Onsite staff credentials): Required if onsite_service is true.
2. For each applicable check, call `inspect(application_id, check_id)`.
3. Record findings and evidence_id from each inspection.
4. If any finding is defective (e.g., `platform_authorization_invalid`), set decision to `request_changes`.
5. Submit report with all applicable checks and the decision.

## Cautions
- Do not assume check applicability based on check names alone.
- Ensure all applicable checks are inspected before submission.
- Use only the current application_id in all tool calls.

Current observations and environment feedback always override this skill.