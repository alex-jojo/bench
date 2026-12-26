# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and structured report submission based on predefined checks and profile attributes.

## Possible Strategies
1. Identify applicable checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Inspect each applicable check using the `inspect` function.
3. Compile findings with evidence IDs from inspections.
4. Submit a report with decision: approve if all findings are consistent, request_changes if any finding is defective.

## Retrieved Lessons
- **multi-select-pr03-r11**: Direct settlement documents (Check C) apply when settlement_channel is direct. Onsite staff credentials (Check F) apply when onsite_service is true.
- **multi-select-pr03-r17**: Entity identity (Check A) applies when onsite_service is true. Platform payment authorization (Check D) applies when settlement_channel is platform.
- **multi-select-pr03-r19**: Data processing terms (Check E) apply when data_access is personal and supplier_tier is premium.

## Execution Checklist
1. **Identify profile attributes**: settlement_region (overseas), settlement_channel (direct), data_access (none), onsite_service (true), supplier_tier (premium).
2. **Select applicable checks**:
   - **Check A (Entity identity)**: Apply when onsite_service is true.
   - **Check C (Direct settlement documents)**: Apply when settlement_channel is direct.
   - **Check F (Onsite staff credentials)**: Apply when onsite_service is true.
3. **Inspect checks**:
   - Call `inspect(application_id, "A")` for Entity identity.
   - Call `inspect(application_id, "C")` for Direct settlement documents.
   - Call `inspect(application_id, "F")` for Onsite staff credentials.
4. **Compile findings**:
   - Use findings and evidence IDs from inspections.
5. **Submit report**:
   - If any finding is defective (e.g., `onsite_qualification_invalid`), set decision to `request_changes`.
   - Otherwise, set decision to `approve`.

## Cautions
- Avoid assuming check requirements based on check names; strictly follow attribute dependencies.
- Ensure all applicable checks are inspected even with defects.
- Do not assume Check B or Check E are required unless attributes explicitly trigger them (e.g., data_access ≠ none for Check E).

Current observations and environment feedback always override this skill.