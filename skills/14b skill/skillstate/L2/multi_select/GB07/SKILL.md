# Packing Policy

- **a** — Always include.

- **b** — Always include.

- **c** — When birthday is true, Include 'c' (Birthday card). When birthday is false, Skip 'c' (Birthday card).

- **d** — When member: true and first_order: false, Include d, observed reward 1 in successful cases (GB07-010). When member: false or first_order: true, Skip d, observed reward 0 in all cases (GB07-002).

- **e** — When gift_wrap is true, Include e, observed reward 1 for correct inclusion in gift_wrap scenarios (GB07-011). When gift_wrap is false, Skip e, observed reward 0 for unnecessary inclusion in non-gift_wrap scenarios (GB07-003).

- **f** — When courier: true, Include 'f' (Extra cushioning pad). Observed reward 1 when courier is true, confirming requirement. When courier: false, Skip 'f' (Extra cushioning pad). Observed reward 0 when courier is false, confirming non-requirement.

- **x** — Always skip.

- **y** — Always skip.
