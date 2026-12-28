

if company_equipment is false and cross_city_move is false, then add_section(d)

if cross_city_move is false, then add_section(b)

if company_equipment is true or (normally_remote is true and support_requested is true), then add_section(f)

exclude a if support_requested is false and cross_city_move is false
