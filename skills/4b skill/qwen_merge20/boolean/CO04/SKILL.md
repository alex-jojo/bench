

```markdown
If the file path starts with `sdk/src/payments/` and does not contain `generated`, `v2`, or `models` directories, the team is `@example/payments`. If the path contains `generated` (any depth), the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/` and the next directory is `payments`, the team is `@example/payments`. If the path starts with `sdk/tests/` and contains `generated`, the team is `@example/sdk-tooling`. If the path contains `v2` (any depth), the team is `@example/core`. If none of the above conditions are met, the default team is `@example/core`.
```