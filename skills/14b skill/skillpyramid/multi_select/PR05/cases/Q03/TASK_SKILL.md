# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on attribute-driven check applicability.

## Possible Strategies
1. Identify applicable checks based on public attributes (data_access, onsite_service, settlement_channel, etc.)
2. Use the inspect tool to evaluate each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit a report with decision based on findings

## Retrieved Lessons
- Check C (Direct settlement documents) applies only when settlement_channel is "direct" (r19, r02)
- Check E (Data processing terms) applies when data_access is "personal" (r19, r11)
- Check F (Onsite staff credentials) applies when onsite_service is true (r19, r11)
- Check D (Platform payment authorization) applies when settlement_channel is "platform" (r19, r03)
- Check B (Account ownership) applies when supplier_tier is "premium" and data_access is "personal" (r19)
- Check A (Entity identity) is unresolved but applied in examples with personal data_access (r03, r11)

## Execution Checklist
1. Identify public attributes from application profile
2. Select applicable checks based on:
   - settlement_channel = "platform" → Check D
   - data_access = "personal" → Check B, E
   - onsite_service = true → Check F
   - supplier_tier = "premium" → Check B
3. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id
4. Submit report with:
   - All applicable checks (with findings and evidence_ids)
   - Decision: approve if all findings are "consistent", else request_changes

## Cautions
- Check A applicability is unresolved but included in examples with personal data_access
- Ensure checks are evaluated based on correct attributes, not assumptions
- Respect the 12-call budget limit
- Do not assume check applicability without evidence
- Use only current application data

Current observations and environment feedback always override this skill.