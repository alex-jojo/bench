# determine-file-owner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path under sdk/src/ or sdk/tests/ directories based on the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the repository's CODEOWNERS policy by checking directory structure rules. Prioritize conditions that directly match the path's structure.

## Retrieved Lessons
- CO-co02-h03: Delegates team determination logic to a reusable payments core skill for file paths under sdk/src/ or sdk/tests/ directories.
- CO-co02-h07: Delegates team determination logic to a shared core skill based on directory structure and file path components.
- CO-co02-h12: Delegates file path analysis to the payments-core-logic skill to determine the appropriate team based on directory structure and file type.
- CO-co02-h14: Delegates team ownership determination for payment-related files under sdk/src/payments/ or sdk/tests/payments/ to a shared core logic skill.
- CO-co02-h17: Delegates payments module team determination logic to payments-core-logic for file paths under sdk/src/payments/v2/custom/models/.
- payments-core-logic: Provides the foundational operations for the payments module, including versioning, model handling, and directory-based team determination.

## Execution Checklist
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).  
   - Path: `sdk/src/payments/v1/generated/codecs/refund_codec.py`  
   - Directory after `sdk/src/`: `payments` → **Condition a is true**.  
   - Team assigned: `@example/payments` (per condition a).  

2. If condition a is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) in the path.  
   - `generated` is present, but condition a takes precedence.  

3. Default to `@example/core` if no conditions are met.  
   - Not applicable here since condition a is satisfied.

## Cautions
- Ensure conditions are evaluated in order. Avoid overwriting higher-priority conditions with lower-priority ones.  
- Verify that the path structure matches the exact rules (e.g., `payments` directory immediately after `sdk/src/` or `sdk/tests/`).  
- The filename extension (`.py`) is not used for team determination in this context.  

Current observations and environment feedback always override this skill.