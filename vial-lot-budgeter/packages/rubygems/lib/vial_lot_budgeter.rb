# frozen_string_literal: true
module VialLotBudgeter
  VERSION = "1.0.0"
  def self.discount_rate(vial_count)
    raise ArgumentError, "vial_count must be >= 1" unless vial_count.is_a?(Integer) && vial_count >= 1
    return 0.20 if vial_count >= 10
    return 0.15 if vial_count >= 5
    0.0
  end
  def self.calculate(vial_count:, unit_price:, mg_per_vial:, aliquots_per_vial: 10)
    raise ArgumentError, "positive values required" unless unit_price > 0 && mg_per_vial > 0 && aliquots_per_vial >= 1
    rate = discount_rate(vial_count)
    list_total = vial_count * unit_price.to_f
    savings = list_total * rate
    net_total = list_total - savings
    total_mg = vial_count * mg_per_vial.to_f
    {
      vial_count: vial_count, discount_pct: (rate * 100).round,
      list_total: list_total.round(2), savings: savings.round(2), net_total: net_total.round(2),
      effective_unit_price: (net_total / vial_count).round(2), total_mg: total_mg.round(3),
      cost_per_mg: (net_total / total_mg).round(2), cost_per_aliquot: (net_total / (vial_count * aliquots_per_vial)).round(2)
    }
  end
end
