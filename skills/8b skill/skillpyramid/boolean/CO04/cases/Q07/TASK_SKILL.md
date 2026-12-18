# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and filename against prioritized rules to select the correct team from [@example/payments, @example/quality, @example/sdk-tooling, @example/core].

## Possible Strategies
1. Check if the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/'
2. Check if the path starts with 'sdk/tests/'
3. Check for presence of 'generated', 'v2', or 'models' directories at any depth
4. If all prior conditions fail, use the default rule (filename ending with .py)

## Retrieved Lessons
- Paths with 'generated', 'v2', or 'models' directories at any depth map to @example/sdk-tooling (confirmed by CO-co04-h12 and CO-co04-h18)
- 'sdk/tests/' paths map to @example/quality unless overridden by generated/v2/models directories (from CO-co04-h08)
- 'payments' directories map to @example/payments unless overridden by generated/v2/models (from CO-co04-h07)
- Filenames ending with .py use the default rule when other conditions fail (from CO-co04-h04)

## Execution Checklist
1. Split the path into components and identify the filename
2. Check if the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/' 
   - If true → select @example/payments
3. Check if the path starts with 'sdk/tests/'
   - If true → select @example/quality
4. Check if any directory component is 'generated', 'v2', or 'models' at any depth
   - If true → select @example/sdk-tooling
5. If all prior checks fail and filename ends with .py → select @example/core

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e)
- Filename extensions only matter if all prior conditions fail
- Generated/v2/models directories override payments directories when present
- The default .py rule applies only when no other conditions are met

Current observations and environment feedback always override this skill.