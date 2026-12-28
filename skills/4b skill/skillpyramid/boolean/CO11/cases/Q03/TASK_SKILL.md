# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating directory and filename components against predefined rules.

## Possible Strategies
Evaluate the file path against conditions a-e in order. Conditions check for:
- a: directory after sdk/src/ is payments
- b: path starts with sdk/tests/
- c: directory contains generated
- d: directory contains v2
- e: directory contains models

The first true condition determines the team. If none apply, use the default team.

## Retrieved Lessons
- Delegates to path evaluation skill for structured analysis
- Prioritizes directory components over filename extensions
- Validates conditions in strict order (a → b → c → d → e)

## Execution Checklist
1. Split path into components: ["sdk", "src", "orders", "v1", "generated", "models", "dispatch.py"]
2. Check condition a: "orders" ≠ "payments" → false
3. Check condition b: path does not start with "sdk/tests/" → false
4. Check condition c: "generated" exists in directories → true (first true condition)
5. Assign team: @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict order
- "generated" can appear at any directory depth
- Filename extension (.py) only applies if all conditions are false
- Always verify directory components before filename checks

Current observations and environment feedback always override this skill.