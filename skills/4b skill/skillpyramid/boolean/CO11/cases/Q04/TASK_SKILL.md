# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a team label to a file path based on directory structure and filename rules evaluated in strict priority order.

## Possible Strategies
1. Check if the directory after `sdk/src/` is exactly `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any directory component is exactly `generated` (condition c)
4. Check if any directory component is exactly `v2` (condition d)
5. Check if any directory component is exactly `models` (condition e)
6. Default to `@example/core` if none of the above conditions apply

## Retrieved Lessons
- Condition priority order (a → b → c → d → e) from CO-co11-h17
- Filename ending with `.py` (condition f) only applies if no other conditions are met
- Path components must be checked at any depth (CO-co11-h11)

## Execution Checklist
1. Split path into components: `["sdk", "src", "orders", "v1", "custom", "models", "dispatch.py"]`
2. Check condition a: directory after `sdk/src/` is "orders" → not "payments" → false
3. Check condition b: path starts with `sdk/tests/` → no → false
4. Check condition c: any directory component is "generated" → no → false
5. Check condition d: any directory component is "v2" → path has "v1" → false
6. Check condition e: any directory component is "models" → yes (last component before filename) → true
7. Assign team: `@example/core` (condition e mapping)

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e)
- Filename rules (f) only apply if no other conditions are met
- "models" directory can appear at any depth, not just immediately before the filename
- Path components must be checked at all depths, not just immediate parent directories
- Always verify that the team label matches one of the allowed options
- Current observations and environment feedback always override this skill