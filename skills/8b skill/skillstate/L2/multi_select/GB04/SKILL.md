# Packing Policy

- **a** — Always include.

- **b** — Include if gift_wrap is true. Skip if gift_wrap is false.

- **c** — When birthday is true and gift_wrap is true, Include option 'c' (Birthday card). Observed effect: reward 1 in cases where both birthday and gift_wrap are true (e.g., GB04-009). Skip option 'c' (Birthday card). Observed effect: reward 0 in cases where birthday or gift_wrap are false (e.g., GB04-001).

- **d** — Always include.

- **e** — Include if gift_wrap. Always skip.

- **f** — Include if gift_wrap. Always skip.

- **x** — Always skip.

- **y** — Always skip. Unresolved — The inclusion of 'y' (Coaster) is consistently observed across all order configurations, but its reward is 0 in all cases. Task_success varies (some successful, some failed), indicating no clear correlation with order attributes. The fixed policy may require 'y' universally, but evidence shows it may not be needed. No attribute consistently predicts 'y' inclusion, making conditional rules uncertain.
