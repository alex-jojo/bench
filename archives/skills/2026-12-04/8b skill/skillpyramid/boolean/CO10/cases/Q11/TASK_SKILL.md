# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory immediately after `sdk/src/` or `sdk/tests/`)
2. If not, check if the path starts with `sdk/tests/` (condition **b**)
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions **c/d/e**)
4. Default to `@example/core` if none of the above conditions are met

## Retrieved Lessons
- **CO-co10-h08**: Paths with `payments` directory directly map to `@example/payments`
- **CO-co10-h04**: `v2` directories override lower-priority conditions when higher-priority conditions fail
- **co-co10-h06**: `v2` directory presence triggers `@example/sdk-tooling` assignment

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` → [`sdk`, `src`, `orders`, `v2`, `custom`, `codecs`, `dispatch_codec.ts`]
2. Check condition **a**: Directory after `sdk/src/` is `orders` ≠ `payments` → **false**
3. Check condition **b**: Path does not start with `sdk/tests/` → **false**
4. Check conditions **c/d/e**: Path contains `v2` directory → **true**
5. Apply team assignment for `v2` directories → `@example/sdk-tooling`

## Cautions
- Assumes path components are correctly split
- Depends on CODEOWNERS policy hierarchy
- Does not handle nested `payments` directories or ambiguous path structures
- `v2` directories override lower-priority conditions when higher-priority conditions fail

Current observations and environment feedback always override this skill.