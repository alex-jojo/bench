# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by evaluating directory structure against predefined conditions in a specific order.

## Possible Strategies
1. Split the file path into components and check each condition in sequence.
2. Use the first true condition (a → b → c → d → e) to determine the team; if none are met, default to `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → b → c → d → e → default).
- **CO-co07-h14**: Applies first true condition logic to directory-based team assignment.
- **CO-co07-h01**: Uses path analysis to determine team based on directory structure.

## Execution Checklist
1. Split the path into components: `["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.ts"]`.
2. Check if the directory immediately after `sdk/src/` is `payments` (a): No (`orders` is the directory).
3. Check if the path starts with `sdk/tests/` (b): No (`sdk/src/` is the prefix).
4. Check if any directory component is `generated` (c): No (`generated` is not in the path).
5. Check if any directory component is `v2` (d): Yes (`v2` is present).
6. Apply condition d: Return `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → default).
- File extensions (e.g., `.ts`) do not influence team determination.
- The default team (`@example/core`) is only used when none of the conditions are met.
- Current observations and environment feedback always override this skill.