

pack(a) when true
pack(b) when true
if birthday is true then pack(c)
if gift_wrap is true then pack(e) and pack(d)
if first_order is true then pack(d)
if courier is true and gift_wrap is true then pack(f)
if member is true then pack(x) or pack(y)

When sealing, the box must contain exactly one unit of every required item (determined by above rules) and no other items. Any extra items or missing required items result in task_success=false.

Each item's inclusion is determined by at most two attributes. For instance, 'x' (Brand sticker) is required when member is true or gift_wrap is true, not when courier is true.
