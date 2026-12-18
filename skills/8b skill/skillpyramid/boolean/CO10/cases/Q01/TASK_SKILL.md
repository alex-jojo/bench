# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename patterns according to the CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **sdk-team-assignment**: Uses directory structure analysis and filename pattern matching to determine ownership. Conditions are evaluated in sequence with strict precedence. The presence of `generated`/`models` directories at any depth affects team assignment.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - For `sdk/src/payments/v1/generated/models/refund.ts`, this is **true**.  
  - **Action**: Assign to `@example/payments` immediately.  

- **Verify no conflicting conditions**: Ensure no other conditions (b/c/d/e) override this result.  
  - The path does **not** start with `sdk/tests/`, and while `generated`/`models` directories exist, condition a already applies.  

- **Default fallback**: Only use `@example/core` if all conditions fail.  

## Cautions
- Conditions are evaluated in strict order: earlier conditions take precedence.  
- Filename extensions (e.g., `.ts`) only matter for condition f (not triggered here).  
- The presence of `generated`/`models` directories at any depth affects team assignment **only if** earlier conditions fail.  

Current observations and environment feedback always override this skill.