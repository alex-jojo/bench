# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section selection for onboarding work orders based on employee facts and company policy

## Possible Strategies
Evaluate the `support_requested` flag first. When true, prioritize section e (Relocation support) as required. Verify against policy that explicitly links this flag to the section, even when other conditions like cross_city_move are false.

## Retrieved Lessons
- From multi-select-ol12-r17: When support_requested is true, sections x and y were rewarded in specific trajectories, but policy explicitly warns against assuming name matches imply requirements. However, this case shows that e was not added when support_requested was true, leading to failure.
- From multi-select-ol12-r09: Section e is required when support_requested is true, regardless of cross_city_move. This aligns with the policy that decisions must rely on facts, not assumptions about section names.

## Execution Checklist
1. Check if `support_requested` is true in the work order flags
2. If true, add section e (Relocation support) using add_section("e")
3. Verify no other facts (like cross_city_move) override this requirement
4. Do not add sections not explicitly tied to true facts (e.g., x, y, a, d, c, f)

## Cautions
- Do not assume section names imply requirements; verify against policy explicitly
- Avoid adding sections like x or y unless policy directly links them to true facts
- Ensure only one instance of e is added to avoid duplication

Current observations and environment feedback always override this skill.