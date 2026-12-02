# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after sdk/tests/).
2. If not, check condition b (path starts with sdk/tests/).
3. If neither, check conditions c (generated), d (v2), or e (models).
4. If none match, default to @example/core.

## Retrieved Lessons
- **Condition a** takes precedence: Paths starting with `sdk/tests/` followed by `payments/` map to `@example/payments` (CO-co07-h10).
- **Condition e** (models directory) can override other conditions if a is not met (CO-co07-h03).
- **Condition b** (sdk/tests/ prefix) maps to `@example/quality` if a is not satisfied (CO-co07-h02).
- **Condition d** (v2 directory) maps to `@example/core` if higher conditions are not met (CO-co07-h20).

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/tests/` and have `payments/` immediately after?  
  - For `sdk/tests/payments/v1/custom/models/test_refund.py`, **yes**.  
  - Assign team: `@example/payments`.

- **If condition a fails**:  
  - Check condition b: Does the path start with `sdk/tests/`?  
    - **Yes** → Assign team: `@example/quality`.  
  - Else, check conditions c, d, e in order.  
    - **Condition c (generated)**: Does the path contain `generated/`?  
      - **No**.  
    - **Condition d (v2)**: Does the path contain `v2/`?  
      - **No**.  
    - **Condition e (models)**: Does the path contain `models/`?  
      - **Yes** → Assign team: `@example/payments`.  
  - If none match, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Condition a always takes precedence over others.  
- Check directory components at all depths for conditions c, d, and e.  
- The filename ending in `.py` (condition f) does not override condition a.  
- Ambiguities (e.g., `models/` in paths with `payments/`) are resolved by condition priority.  
- Always prioritize condition a when the path starts with `sdk/tests/` and contains `payments/`.  

Current observations and environment feedback always override this skill.