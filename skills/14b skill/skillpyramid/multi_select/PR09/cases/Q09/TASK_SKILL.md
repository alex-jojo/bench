# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using conditional checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Identify checks that apply based on public attributes:
   - Check C (Direct settlement documents) applies only if settlement_channel is direct.
   - Check F (Onsite staff credentials) applies only if onsite_service is true.
   - Check E (Data processing terms) applies if data_access is personal or anonymous.
   - Check D (Platform payment authorization) applies if settlement_channel is platform.
   - Check A (Entity identity) and B (Account ownership) are generally required unless explicitly excluded.

2. Use the inspect tool for each applicable check to gather findings and evidence IDs.

3. Submit a report with all applicable checks and a decision (approve/request_changes) based on findings.

## Retrieved Lessons
- Use public attributes to determine check applicability (conditional-check-application-based-on-public-attributes).
- Platform payment authorization (Check D) is required when settlement_channel is platform.
- Data processing terms (Check E) are required when data_access is personal (multi-select-pr09-r06).

## Execution Checklist
1. Determine applicable checks based on public attributes:
   - Current attributes: data_access=personal, settlement_channel=platform, onsite_service=false.
   - Applicable checks: A, B, D, E (C and F excluded based on attributes).

2. For each applicable check (A, B, D, E):
   - Call `inspect(application_id, check_id)` to get findings and evidence IDs.
   - Record findings (e.g., "consistent" or specific defects).

3. Compile findings into a report:
   - Include all applicable checks with their findings and evidence IDs.
   - If any finding is defective (e.g., "platform_authorization_invalid"), set decision to "request_changes".
   - If all findings are consistent, set decision to "approve".

4. Call `submit_report(application_id, report)` with the compiled report.

## Cautions
- Always validate check applicability using public attributes before inspecting.
- Do not assume checks are required unless explicitly determined by attributes.
- Respect the 12-call budget limit, reserving one call for submission.
- Use findings from this episode only; prior inspections are not guaranteed to be valid.

Current observations and environment feedback always override this skill.