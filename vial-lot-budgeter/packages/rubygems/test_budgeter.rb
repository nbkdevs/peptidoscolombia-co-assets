require_relative "lib/vial_lot_budgeter"
r5 = VialLotBudgeter.calculate(vial_count: 5, unit_price: 400000, mg_per_vial: 10)
raise "Expected 15% off" unless r5[:discount_pct] == 15 && r5[:net_total] == 1700000.0
r10 = VialLotBudgeter.calculate(vial_count: 10, unit_price: 433560, mg_per_vial: 10)
raise "Expected 20% off" unless r10[:discount_pct] == 20 && r10[:net_total] == 3468480.0
puts "rubygems tests passed"
