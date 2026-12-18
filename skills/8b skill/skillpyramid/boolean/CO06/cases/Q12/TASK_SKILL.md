# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns using priority rules.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`)
3. Verify if the path starts with `sdk/tests/` (condition **b**)
4. Search for `generated`, `v2`, or `models` directories at any depth (conditions **c**, **d**, **e**)
5. Check if the filename ends with `.py` (condition **f**)

## Retrieved Lessons
- Prioritize directory structure over filename patterns
- Evaluate conditions in exact priority order
- The filename suffix `.py` only triggers the default if previous conditions fail

## Execution Checklist
- Split the path into components: ["sdk", "tests", "orders", "v1", "custom", "codecs", "test_dispatch_codec.py"]
- Check condition **a**: The directory after `sdk/tests/` is "orders" ≠ "payments" → ❌
- Check condition **b**: Path starts with `sdk/tests/` → ✅ Assign to @example/quality
- Skip remaining conditions as earlier conditions take precedence

## Cautions
- Ensure path splitting is consistent
- Conditions must be evaluated in exact priority order
- Filename suffix checks are secondary to directory analysis
- Do not apply conditions from other benchmarks

Current observations and environment feedback always override this skill.