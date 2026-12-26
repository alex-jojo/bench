# File-Path-to-Team-Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Detect code ownership for files in the `sdk/` directory structure using prioritized conditions.

## Possible Strategies
Evaluate path components in order: check for `payments` module first, then `tests` prefix, then presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions match.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Provides the hierarchical condition evaluation framework for determining code ownership. Emphasizes that `@example/payments` takes precedence over `@example/quality`, and presence of `generated`, `v2`, or `models` overrides `@example/quality` but not `@example/payments`.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?  
   - For `sdk/src/payments/v1/generated/codecs/refund_codec.py`: Yes → Assign `@example/payments`.
2. **If not**, check condition b: Does the path start with `sdk/tests/`?  
   - No → Skip to next condition.
3. **If not**, check for presence of `generated`, `v2`, or `models` at any depth?  
   - Yes (`generated` exists) → Assign `@example/core` only if no higher conditions matched.
4. **If none match**, default to `@example/sdk-tooling`.

## Cautions
- Condition a (payments module) takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories only override condition b (`sdk/tests/` prefix), not condition a.
- File extensions (e.g., `.py`) do not influence team assignment unless explicitly stated in conditions.

Current observations and environment feedback always override this skill.