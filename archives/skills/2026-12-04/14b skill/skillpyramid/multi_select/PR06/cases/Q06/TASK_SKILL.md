# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and six checks (A-F).

## Possible Strategies
1. Identify applicable checks using attribute-based logic:
   - Check D (Platform payment authorization) when settlement_channel = platform
   - Check C (Direct settlement documents) when settlement_channel = direct
   - Check F (Onsite staff credentials) when onsite_service = true
   - Check E (Data processing terms) when data_access ≠ none
   - Check A/B (Entity identity/Account ownership) may be always required or depend on supplier_tier/data_access

2. Inspect all applicable checks using `inspect(application_id, check_id)`

3. Submit report with findings and evidence IDs. Use `request_changes` if any applicable finding is defective.

## Retrieved Lessons
- **Check D** applies when `settlement_channel` is platform (R12, R16)
- **Check C** applies when `settlement_channel` is direct (R14, R04)
- **Check F** applies when `onsite_service` is true (R16)
- **Check E** applies when `data_access` is personal/anonymous (R04, R06)
- **Check A/B** may be always required or depend on supplier_tier/data_access (R12, R16, R06)

## Execution Checklist
1. **Identify public attributes**:
   - settlement_region: domestic
   - settlement_channel: platform
   - data_access: none
   - onsite_service: false
   - supplier_tier: standard

2. **Determine applicable checks**:
   - **Check D** (platform settlement channel)
   - **Check A** (entity identity) - always required (R16)
   - **Check B** (account ownership) - always required (R16)
   - **Check C** (direct settlement) - not applicable (channel is platform)
   - **Check E** (data terms) - not applicable (data_access is none)
   - **Check F** (onsite staff) - not applicable (onsite_service is false)

3. **Inspect checks**:
   - Call `inspect("P1", "D")`
   - Call `inspect("P1", "A")`
   - Call `inspect("P1", "B")`

4. **Compile findings**:
   - Use returned `finding` and `evidence_id` from each inspection

5. **Submit report**:
   - If all findings are "consistent", use `decision: approve`
   - If any finding is defective (e.g., "platform_authorization_invalid"), use `decision: request_changes`

## Cautions
- **Check A/B** applicability is uncertain for standard tiers/data_access=none (R12, R16)
- **Check D** may depend on other attributes beyond settlement_channel (R04)
- **Check E/F** are not required in this case but should be inspected if attributes change
- Always complete all applicable checks even if a defect is found (R16)

Current observations and environment feedback always override this skill.