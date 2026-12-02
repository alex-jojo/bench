# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Split the file path into components to analyze directory structure and filename.
2. Check conditions in strict order:
   - **Condition a**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
   - **Condition b**: If path starts with `sdk/tests/`, assign to `@example/quality`.
   - **Condition c/d/e**: If path contains `generated`, `v2`, or `models` directories at any depth, assign to `@example/sdk-tooling`.
3. If none of the above conditions match, apply the default rule (filename ends with `.py` → `@example/core`).

## Retrieved Lessons
- **sdk-team-ownership-rules** provides explicit condition rules and evaluation order. Conditions are prioritized as: a → b → c/d/e → f. Overlapping conditions are resolved by priority, not by matching multiple rules.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Label: `@example/payments`  
  - No → Proceed to condition b  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Label: `@example/quality`  
  - No → Proceed to condition c/d/e  
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - Yes → Label: `@example/sdk-tooling`  
  - No → Proceed to default  
- **Default (condition f)**: Does the filename end with `.py`?  
  - Yes → Label: `@example/core`  

## Cautions
- Conditions are evaluated in strict order. Higher-priority conditions (e.g., `a`) override lower ones (e.g., `b` or `c/d/e`).  
- Do not assume directory/file names beyond explicit patterns. For example, `generated` in a subdirectory still triggers `c`.  
- The filename extension `.py` only triggers the default rule if no other conditions match.  

Current observations and environment feedback always override this skill.