# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in the SDK repository by evaluating directory structure and filename patterns against prioritized conditions.

## Possible Strategies
1. Split the file path into directory components
2. Check conditions in sequence:
   - a) Payments module directory structure
   - b) Test files in sdk/tests/
   - c/d/e) Presence of generated/v2/models directories
3. Apply default rule for .py files

## Retrieved Lessons
- sdk-team-ownership-rules: Prioritize conditions in strict order (a > b > c/d/e > f). Test files in sdk/tests/ (but not payments) map to @example/quality. Presence of v2 directories triggers sdk-tooling ownership.

## Execution Checklist
- Split path into components: sdk, tests, orders, v2, custom, codecs, test_dispatch_codec.py
- Check condition a: No, directory after sdk/tests/ is orders, not payments
- Check condition b: Yes, path starts with sdk/tests/ but not sdk/tests/payments/
- Check conditions c/d/e: No need, condition b already matches
- Apply default f: Not required, condition b already matched

## Cautions
- Conditions must be evaluated in strict order. Test files in sdk/tests/ (but not payments) always map to @example/quality. The presence of v2 directories only affects ownership if higher-priority conditions are not met.

Current observations and environment feedback always override this skill.