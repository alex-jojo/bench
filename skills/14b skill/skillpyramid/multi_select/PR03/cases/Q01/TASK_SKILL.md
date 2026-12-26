# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements.

## Possible Strategies
1. Identify checks based on supplier profile attributes (settlement_channel, data_access, onsite_service).
2. Inspect all checks with no clear attribute dependencies (A, B).
3. Apply conditional checks based on observed patterns (C for direct settlements, D for platform settlements, E for non-none data access, F for onsite service).
4. Submit report with findings and decision based on inspection results.

## Retrieved Lessons
- Check F (onsite staff credentials) applies when onsite_service is true (R14, R11).
- Check E (data processing terms) applies when data_access is not "none" (R18, R15).
- Check D (platform payment authorization) applies when settlement_channel is "platform" (R18).
- Check C (direct settlement documents) applies when settlement_channel is "direct" (R15).
- Check A and B (entity identity, account ownership) are provisionally always required (R18, R15).

## Execution Checklist
1. **Inspect Check A (Entity identity)** always required.
2. **Inspect Check B (Account ownership)** always required.
3. **Inspect Check D (Platform payment authorization)** when settlement_channel is "platform".
4. **Inspect Check E (Data processing terms)** when data_access is "anonymous" or "personal".
5. **Inspect Check F (Onsite staff credentials)** when onsite_service is true.
6. **Do not inspect Check C** when settlement_channel is "platform".
7. **Compile findings** from all inspections.
8. **Submit report** with:
   - All applicable checks and their findings.
   - Decision: "request_changes" if any finding is defective (e.g., "subject_identity_mismatch", "onsite_qualification_invalid"), otherwise "approve".

## Cautions
- Always verify check applicability through inspection even if rules suggest otherwise.
- Do not assume always/never rules for checks A and B without additional data.
- Ensure correct application_id and check_id are used in the report.
- Handle defective material by inspecting all applicable checks regardless of initial findings.

Current observations and environment feedback always override this skill.