# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based check applicability determination and review decision making for supplier applications

## Possible Strategies
1. Analyze application attributes to identify applicable checks
2. Inspect required checks using the inspect tool
3. Document findings and evidence IDs
4. Submit report with decision based on inspection results

## Retrieved Lessons
- Use attribute-based check applicability rules from shared skills
- Inspect all applicable checks regardless of initial findings
- Submit report with all applicable checks and evidence

## Execution Checklist
1. **Identify Applicable Checks**: 
   - Check D (Platform payment authorization) applies due to platform settlement channel
   - Check E (Data processing terms) applies due to personal data access

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "D")` to verify platform authorization
   - Call `inspect("P1", "E")` to check data processing terms

3. **Document Findings**:
   - Record `finding` and `evidence_id` from inspection results

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `approve` if all checks pass, `request_changes` if any findings are defective

## Cautions
- Ensure all applicable checks are inspected before submission
- Verify findings match inspection results
- Follow policy constraints of at most two attribute dependencies per check
- Monitor tool call budget to avoid exhaustion

Current observations and environment feedback always override this skill.