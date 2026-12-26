## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

### Condition Priority Rules
1. If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, team is `@example/payments`
2. If path starts with `sdk/tests/`, team is `@example/quality`
3. If contains `generated/` directory at any depth, team is `@example/core`
4. If contains `v2/` directory at any depth, team is `@example/sdk-tooling`
5. If contains `models/` directory at any depth, team is `@example/core`
6. Default: `@example/core` if none of the above apply