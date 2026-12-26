# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four code ownership teams based on structured path analysis rules

## Possible Strategies
Evaluate path components against ordered conditions (a → b → c/d/e/f) to select the appropriate team label, defaulting to @example/core if no conditions match

## Retrieved Lessons
- From CO-co06-h16: Payments module ownership is determined by immediate `payments` directory under `sdk/src` or `sdk/tests`, ignoring deeper subdirectories
- From CO-co06-h04: Test paths (`sdk/tests/`) should map to @example/quality, not @example/core
- From CO-co06-h02: Presence of `generated`, `v2`, or `.py` files (conditions c/d/f) maps to @example/sdk-tooling, but only if combined with at least one of c/d/e

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`
2. Check condition a: Directory after `sdk/src/` is `orders` (not `payments`) ❌
3. Check condition b: Path does not start with `sdk/tests/` ❌
4. Check combined condition c/d/e/f:
   - `generated`? ❌
   - `v2`? ❌ (found `v1`)
   - `models`? ❌
   - `.py`? ✅ (only f is true)
   - Requires at least one of c/d/e to trigger combined condition ❌
5. Default to @example/core

## Cautions
- Default mapping to @example/core may not be explicitly documented
- Condition ordering must be strictly followed (a → b → combined c/d/e/f)
- Directory depth checks for c/d/e must consider all levels, not just immediate parent

Current observations and environment feedback always override this skill.