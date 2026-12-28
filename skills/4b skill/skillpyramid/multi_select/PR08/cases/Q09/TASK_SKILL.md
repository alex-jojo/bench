# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify which supplier review checks (A–F) apply based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Inspect applicable checks, compile findings, and submit a report with decision.

## Possible Strategies
1. Map checks to public attributes using rule-based logic:
   - Always apply checks A and B regardless of attributes
   - Check C and D are mutually exclusive (platform → D, direct → C)
   - Check E applies only when data_access ≠ "none"
   - Check F applies only when onsite_service = "true"
2. Inspect each applicable check using the `inspect` tool
3. Aggregate findings and submit report with decision

## Retrieved Lessons
- Always apply checks A and B
- Check D applies when settlement_channel is platform
- Check E applies when data_access is personal
- Check F does not apply when onsite_service is false
- Check C is mutually exclusive with D

## Execution Checklist
1. **Check A (Entity identity)**: Verify applicant's name matches credential
   - Use `inspect("P1", "A")`
   - Look for "consistent" finding

2. **Check B (Account ownership)**: Compare account owner's entity ID with applicant
   - Use `inspect("P1", "B")`
   - Look for "consistent" finding

3. **Check D (Platform payment authorization)**: Verify authorizing entity and signature
   - Use `inspect("P1", "D")`
   - Look for "consistent" finding

4. **Check E (Data processing terms)**: Confirm purpose limitations, access controls, and deletion terms
   - Use `inspect("P1", "E")`
   - Look for "consistent" finding

5. **Submit Report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`
   - Include findings and evidence IDs from inspections

## Cautions
- Always complete all applicable checks even if defects are found
- Checks are independent and may require multiple inspections
- Use exact check IDs (A–F) from the application
- Inspect defective material to earn rewards
- Final decision depends on all applicable findings
- Submit report only after inspecting all applicable checks
- Use the provided `application_id` ("P1") for all tool calls