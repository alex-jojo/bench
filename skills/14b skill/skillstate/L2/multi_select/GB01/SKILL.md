# Packing Policy

- **a** — Include 'Tea' (a) as it is always required based on successful cases where it was included and rewarded.

- **b** — Always include.

- **c** — When birthday is true, Include 'c' (Birthday card) with observed reward 1 for first pack. When birthday is false, Skip 'c' (Birthday card) with no observed reward for packing.

- **d** — When gift_wrap is true and courier is false, Include d, observed effect: reward 1 and task_success true in cases R12, R16. When courier is true and other attributes are false, Skip d, observed effect: reward 0 and task_success false in case R15. Unresolved: conflicting evidence prevents determination of required status for d in other scenarios. Unresolved — Conflicting evidence prevents determination of required status for d in scenarios not covered by the above conditions.

- **e** — Include if gift_wrap: true. Skip if gift_wrap: false.

- **f** — When courier is true, Include 'f' (Extra cushioning pad), observed reward 1 for required item. When courier is false, Skip 'f' (Extra cushioning pad), observed reward 0 for unneeded item.

- **x** — Always skip. Include if unresolved.

- **y** — Always skip.
