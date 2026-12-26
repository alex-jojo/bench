# SDK file ownership

Apply these rules in order; stop at the first match.

1. **Payments module and `.py` filename → `@example/payments`.** This wins even for v2 tests (H07, H12). H01–H02 show why the extension matters.
2. **Tests under `v2` → `@example/quality`.** This applies to both custom and generated files (H06, H09) and takes precedence over generated models (H08).
3. **Both `generated` and `models` directories → `@example/sdk-tooling`.** This is inferred from the generated/custom contrast in H04 and H11; H10 and H15 show that neither directory alone is enough.
4. **Otherwise → `@example/core`.** H16 confirms the default; H02 and H05 show that partial matches still fall through.

This is the only allowed rule list consistent with H01–H20.