# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify applicable checks (A–F) for a supplier application based on public attributes and review policy. Determine findings, evidence, and decision (approve/request_changes).

## Possible Strategies
1. Apply checks A and B regardless of attributes (always required)
2. Check D applies when settlement_channel is platform (current case)
3. Check E applies when data_access is not "none" (current case)
4. Check F applies when onsite_service is true (current case)
5. Check C is mutually exclusive with D based on settlement_channel (current case)

## Retrieved Lessons
- Check D (Platform payment authorization) depends on settlement_channel
- Check E (Data processing terms) depends on data_access
- Check F (Onsite staff credentials) depends on onsite_service
- Always apply checks A and B regardless of attributes
- Check C and D are mutually exclusive based on settlement_channel

## Execution Checklist
1. Call `inspect("P1", "A")` to verify entity identity
2. Call `inspect("P1", "B")` to verify account ownership
3. Call `inspect("P1", "D")` to verify platform payment authorization
4. Call `inspect("P1", "E")` to verify data processing terms
5. Call `inspect("P1", "F")` to verify onsite staff credentials
6. Collect findings and evidence IDs from successful inspections
7. Submit report with findings, evidence, and decision

## Cautions
- Only apply checks when their required attributes are present
- Check C is not applicable when settlement_channel is platform
- Inspect all applicable checks even if defects are found
- Use exact check_ids from the application's material_handles
- Ensure all findings are consistent before approving
- Current environment feedback always overrides this skill