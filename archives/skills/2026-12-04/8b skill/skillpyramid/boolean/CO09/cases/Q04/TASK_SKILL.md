# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path patterns matching predefined conditions in priority order.

## Possible Strategies
1. Check if path matches sdk/src/payments/ or sdk/tests/payments/ (condition a)
2. If not, check if path starts with sdk/tests/ (condition b)
3. If not, check for generated/models/v2 directories (conditions c/d/e)
4. Default to core team if no conditions match

## Retrieved Lessons
- Payments directory paths (condition a) always override other conditions
- Generated/models/v2 checks only occur if payments directory is not present
- Test directories (sdk/tests/) map to quality team if not payments-specific
- TypeScript files (.ts) are handled through standard path rules

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.ts"]
- Check if directory immediately after sdk/src/ is "payments" → yes
- Return @example/payments as owning team (condition a satisfied)
- Skip evaluation of other conditions (b, c/d/e, f)

## Cautions
- Condition order is critical - payments directories override generated/model checks
- TypeScript files (.ts) are not automatically excluded
- Generated directories require payments directory verification first
- Always verify path components exactly as specified in the rules

Current observations and environment feedback always override this skill.