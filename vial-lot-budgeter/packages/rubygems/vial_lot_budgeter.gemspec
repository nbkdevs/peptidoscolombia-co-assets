Gem::Specification.new do |s|
  s.name        = "vial_lot_budgeter"
  s.version     = "1.0.0"
  s.summary     = "Offline laboratory vial lot procurement and tiered volume discount calculator."
  s.description = "Computes multi-vial laboratory study budgets with tiered volume discounts (15% at 5+ vials, 20% at 10+ vials) and cost per mg. For laboratory research use only."
  s.authors     = ["NBK Devs"]
  s.email       = "nbkdevs@gmail.com"
  s.files       = ["lib/vial_lot_budgeter.rb", "README.md", "LICENSE"]
  s.homepage    = "https://www.peptidoscolombia.co/bulk-discounts/"
  s.license     = "MIT"
  s.required_ruby_version = ">= 3.0.0"
  s.metadata = {
    "homepage_uri" => "https://www.peptidoscolombia.co/bulk-discounts/",
    "source_code_uri" => "https://github.com/nbkdevs/vial-lot-budgeter",
    "documentation_uri" => "https://www.rubydoc.info/gems/vial_lot_budgeter"
  }
end
