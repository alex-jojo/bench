# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify code ownership by evaluating file paths against ordered directory and filename conditions.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check conditions in order: 
   - a) Payments directory (sdk/src/payments/ or sdk/tests/payments/)
   - b) Tests path (sdk/tests/)
   - c/d/e) Special directories (generated, v2, models) at any depth
3. Map the first true condition to the corresponding team

## Retrieved Lessons
- Use directory structure to determine ownership priority
- Evaluate conditions in strict order with no overlaps
- The filename pattern (.py) is not directly used for team assignment

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "custom", "models", "refund.py"]
- Check if path starts with sdk/src/payments/ (condition a) → true
- Confirm no need to check remaining conditions
- Assign team @example/payments based on condition a

## Cautions
- Ensure path splitting correctly handles multiple slashes
- Verify conditions are evaluated in the specified order
- Handle edge cases where directories might match multiple patterns

Current observations and environment feedback always override this skill.