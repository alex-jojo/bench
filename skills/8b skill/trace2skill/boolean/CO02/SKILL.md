# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition B first**: If path starts with `sdk/tests/`, route to @example/quality (overrides all other conditions).
2. **Check condition A**: If directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, route to @example/payments.
3. **Check conditions C/D/E**: If any directory component is `generated`, `v2`, or `models` (at any depth), route to @example/sdk-tooling.
4. **Default**: If none apply, route to @example/core (filename suffix or unclassified paths).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Test paths (b)** override all other conditions. Example: `sdk/tests/payments/file.py` → @example/quality.
2. **Payments directory (a)** takes precedence over deeper directories. Example: `sdk/src/payments/v2/models/file.py` → @example/payments.
3. **Generated/v2/models (c/d/e)** apply only if higher-priority conditions fail. Example: `sdk/src/models/schema.py` → @example/sdk-tooling.
4. **Default (f)**: `.py` files default to @example/core if no other conditions apply.

### Team Mapping
- `a` → @example/payments
- `b` → @example/quality
- `c/d/e` → @example/sdk-tooling
- `f` (default) → @example/core

## References
Consult a linked note when applicable to the current path.


## References

- [Condition Prioritization](references/condition-prioritization.md): Strict evaluation order for reliable routing.
- [Directory Parsing](references/directory-parsing.md): Split paths into components and prioritize immediate directories.

## File references/condition-prioritization.md

## Condition Prioritization

### Key Rules
- **Test paths (b)** always override other conditions.
- **Payments directory (a)** takes precedence over deeper directories (c/d/e).
- **Generated/v2/models (c/d/e)** apply only if higher-priority conditions fail.
- **File extensions (f)** are last unless no other conditions apply.

Always split paths into components and scan for these patterns at all depths.

## File references/directory-parsing.md

### Directory Parsing Rules
1. Split paths with `/` to get components.
2. For condition a: Check if `sdk/src/` or `sdk/tests/` is directly followed by `payments`.
3. For conditions c/d/e: Search all components for `generated`, `v2`, or `models` regardless of depth.
4. Always evaluate condition a before other directory-based conditions.

