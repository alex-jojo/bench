# Codeowners Team Determination by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path in the SDK source directory based on path components and repository rules.

## Possible Strategies
1. Split the file path into components
2. Check for matching conditions in order of priority (a, b, c, d, e, f)
3. Apply the first true condition to select the team
4. Use default rules if no conditions are met

## Retrieved Lessons
- Use payments-module-logic for paths in sdk/src/payments/
- Analyze directory components for v2, generated, or models
- Prioritize conditions that match the SDK structure

## Execution Checklist
- Split the file path into components: ["sdk", "src", "orders", "v2", "custom", "codecs"]
- Check condition a: directory after sdk/src/ is payments? No (directory is "orders")
- Check condition b: path starts with sdk/tests? No
- Check condition c: directory component is generated? No
- Check condition d: directory component is v2? Yes (v2 is a directory component)
- Check condition e: directory component is models? No
- Check condition f: filename ends with .py? Yes (dispatch_codec.py)
- Apply first true condition (d) which matches v2 directory component
- Default team for paths in sdk/src/orders/... is @example/core

## Cautions
- Ensure the path is split correctly and conditions are evaluated in order of priority
- Verify that v2 directory components do not override payments module logic
- Confirm that the default team assignment is correct for order-related files
- Current observations and environment feedback always override this skill