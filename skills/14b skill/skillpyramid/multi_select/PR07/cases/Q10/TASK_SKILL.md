# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements.

## Possible Strategies
Evaluate each of the six checks (A-F) against the supplier's profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicability. Use inspect() for each applicable check, compile findings, and submit a report with approve/request_changes decision based on material consistency.

## Retrieved Lessons
- **multi-select-pr07-r03**: Direct settlement documents (C) apply when settlement_channel == "direct". Data processing terms (E) apply when data_access == "personal". Onsite staff credentials (F) apply when onsite_service == true.
- **multi-select-pr07-r05**: Platform payment authorization (D) applies when settlement_channel == "platform". Data processing terms (E) may apply when data_access != "none".
- **multi-select-pr07-r13**: Direct settlement documents (C) apply when settlement_channel == "direct". Onsite staff credentials (F) do not apply when onsite_service == false.
- **multi-select-pr07-r16**: Direct settlement documents (C) apply when settlement_channel == "direct". Data processing terms (E) apply when data_access == "personal".
- **multi-select-pr07-r20**: Platform payment authorization (D) applies when settlement_channel == "platform". Data processing terms (E) apply when data_access == "anonymous".

## Execution Checklist
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).
2. **Apply checks** based on observed conditions:
   - **Check C** if `settlement_channel: direct`.
   - **Check E** if `data_access: personal`.
   - **Check F** if `onsite_service: true`.
   - **Check D** if `settlement_channel: platform`.
   - **Check A and B** require additional data to confirm conditions (unresolved).
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.
4. **Submit a report** with findings and evidence IDs. If any check has a defective finding (e.g., `onsite_qualification_invalid`), use `decision: request_changes`.

## Cautions
- Do not assume check applicability based solely on check name (e.g., platform authorization check D may not apply for direct settlement_channel).
- Must evaluate each check independently according to the fixed organizational policy.
- Ensure report contains only applicable checks with their specific finding codes and evidence IDs.
- **Check A and B** applicability is unresolved and may require additional data or inspection based on environment feedback.

Current observations and environment feedback always override this skill.