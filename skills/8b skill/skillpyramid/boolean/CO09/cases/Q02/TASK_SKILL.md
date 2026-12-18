# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to team ownership labels using hierarchical directory conditions and filename patterns.

## Possible Strategies
1. Split the path into components and evaluate conditions in order:
   - Check if path matches payments module (a)
   - Check if path matches test directory (b)
   - Check for generated/v2/models directories (c/d/e)
   - Default to core for .py files (f)

## Retrieved Lessons
- sdk-team-ownership-rules: 
  - Payments module (sdk/src/payments/ or sdk/tests/payments/) → @example/payments
  - Test directories (sdk/tests/) → @example/quality
  - Generated/v2/models directories → @example/sdk-tooling
  - .py files → @example/core (only if no other conditions apply)

## Execution Checklist
- Split path into components: sdk/src/orders/v2/custom/codecs/dispatch_codec.ts → ["sdk","src","orders","v2","custom","codecs","dispatch_codec.ts"]
- Check condition a: Is path starting with sdk/src/payments/ or sdk/tests/payments/? No
- Check condition b: Is path starting with sdk/tests/? No
- Check conditions c/d/e: Does any directory component equal generated, v2, or models? Yes (v2)
- Apply label: @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict order: a > b > (c/d/e) > f
- Paths with v2 in any directory component (e.g., sdk/src/orders/v2/...) map to sdk-tooling
- .ts files do not trigger the .py default condition
- Test directories (sdk/tests/) always map to quality unless they're payments directories

Current observations and environment feedback always override this skill.