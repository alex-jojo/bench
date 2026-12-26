# Codeowner Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership by analyzing file paths against defined conditions and default rules.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check for condition a (payments directory) first
3. Check for condition b (tests root) next
4. Check for condition c (generated directory) 
5. Check for condition d (v2 directory)
6. Check for condition f (py file extension)
7. Default to @example/core if all conditions fail

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` always map to @example/payments (CO-co07-h15)
- `generated` directories (condition c) can map to @example/payments but this was incorrect in some cases (CO-co07-h05)
- `v2` directories (condition d) map to @example/quality (CO-co07-h07)
- Paths starting with `sdk/tests/` map to @example/quality (CO-co07-h02)
- The default team is @example/core when no conditions match

## Execution Checklist
- Split path into components: sdk, src, orders, v1, custom, codecs, dispatch_codec.ts
- Check condition a: No (directory after src is orders, not payments)
- Check condition b: No (path starts with src, not tests)
- Check condition c: No (no generated directory)
- Check condition d: No (no v2 directory)
- Check condition f: No (.ts file, not .py)
- Default to @example/core since no conditions match

## Cautions
- Default team assumption may not be explicitly defined in all cases
- Overlapping condition matches require priority ordering as defined
- File extensions are checked last and only apply to .py files
- Some conditions (like generated directories) may have conflicting mappings

Current observations and environment feedback always override this skill.