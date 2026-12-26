## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

### Evaluation Order
1. **(d AND f)** → @example/payments
2. **(b AND NOT (c OR d OR e))** → @example/quality
3. **((c OR d OR e) AND f)** → @example/sdk-tooling
4. **Default** → @example/core

### Key Rules
- Paths with `v2` directory and `.py` extension are prioritized for @example/payments.
- Test files (`sdk/tests/`) without `generated`, `v2`, or `models` directories go to @example/quality.
- Files with `generated`, `v2`, or `models` directories **and** `.py` extension go to @example/sdk-tooling.
- All else default to @example/core.