# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path structure using prioritized conditions mapping to team ownership rules.

## Possible Strategies
1. Parse the file path into directory components and filename
2. Check conditions in priority order: 
   - Condition a: Check if path contains "payments" directory immediately after "sdk/src/" or "sdk/tests/"
   - Condition b: Check if path starts with "sdk/tests/"
   - Condition d/e: Check if any directory component is "v2" or "models" (at any depth)
3. Apply default rule if no conditions match

## Retrieved Lessons
- Use prioritized conditions (a > b > d/e) with strict order evaluation
- Treat "v2" and "models" directories as separate conditions that override lower priority rules
- Ignore filename extensions for ownership determination except in condition b

## Execution Checklist
- Split path into components: ["sdk", "src", "orders", "v2", "custom", "models", "dispatch.ts"]
- Check if any component is "v2" or "models" (found: "v2", "models")
- Apply condition d/e: Assign to @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict priority order: a → b → d/e
- The presence of "v2" or "models" directories at any depth triggers sdk-tooling ownership
- Filename extensions (.ts) are ignored for ownership rules

Current observations and environment feedback always override this skill.