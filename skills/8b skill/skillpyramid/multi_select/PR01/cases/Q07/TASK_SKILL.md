# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on material consistency.

## Possible Strategies
1. Determine applicable checks using attribute relationships from the retrieved rules
2. Inspect all applicable checks to gather evidence
3. Compile findings and evidence IDs
4. Submit report with approval or request changes decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when supplier_tier is standard or data_access is anonymous
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check F (Onsite Staff Credentials) applies when onsite_service is true
- Defective findings require continuing inspections but don't invalidate applicability

## Execution Checklist
1. **Check A**: Call inspect("P1","A") to verify entity identity
2. **Check B**: Call inspect("P1","B") to verify account ownership (required for standard tier)
3. **Check C**: Call inspect("P1","C") to verify direct settlement documents
4. **Check F**: Call inspect("P1","F") to verify onsite staff credentials
5. **Submit Report**: Compile findings and submit with decision based on consistency

## Cautions
- Continue inspections even if one finding is defective
- Ensure all applicable checks are included in the report
- Use "request_changes" if any findings are defective, otherwise "approve"
- Verify evidence IDs match inspection results

Current observations and environment feedback always override this skill.