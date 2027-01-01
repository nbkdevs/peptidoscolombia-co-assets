//! Offline laboratory Certificate of Analysis (COA) lot record auditor.
//! For laboratory research use only. Not medical advice.

#[derive(Debug, Clone)]
pub struct CoaInput {
    pub batch_id: String,
    pub hplc_purity_pct: f64,
    pub theoretical_mw_da: f64,
    pub observed_mw_da: f64,
    pub nominal_mass_mg: f64,
    pub net_content_pct: f64,
}

#[derive(Debug, Clone, PartialEq)]
pub struct CoaReport {
    pub batch_id: String,
    pub purity_grade: String,
    pub passes_analytical_grade: bool,
    pub mass_diff_da: f64,
    pub mass_error_ppm: f64,
    pub ms_identity_match: bool,
    pub net_compound_mass_mg: f64,
}

fn round3(v: f64) -> f64 { (v * 1000.0).round() / 1000.0 }

pub fn audit_lot(input: &CoaInput) -> Result<CoaReport, &'static str> {
    if input.batch_id.trim().is_empty() { return Err("batch_id must not be empty"); }
    if !(0.0..=100.0).contains(&input.hplc_purity_pct) { return Err("hplc_purity_pct out of range"); }
    if input.theoretical_mw_da <= 0.0 || input.observed_mw_da <= 0.0 { return Err("molecular weights must be positive"); }
    if input.nominal_mass_mg <= 0.0 || !(0.0..=100.0).contains(&input.net_content_pct) { return Err("invalid mass/net content"); }

    let diff_da = input.observed_mw_da - input.theoretical_mw_da;
    let ppm = (diff_da.abs() / input.theoretical_mw_da) * 1_000_000.0;
    let ms_match = diff_da.abs() <= 1.0 || ppm <= 500.0;
    let grade = if input.hplc_purity_pct >= 98.0 { "Analytical (>=98%)" } else if input.hplc_purity_pct >= 95.0 { "Standard Research (95-97.9%)" } else { "Below Standard (<95%)" };
    let net_mg = input.nominal_mass_mg * (input.net_content_pct / 100.0) * (input.hplc_purity_pct / 100.0);

    Ok(CoaReport {
        batch_id: input.batch_id.trim().to_string(),
        purity_grade: grade.to_string(),
        passes_analytical_grade: input.hplc_purity_pct >= 98.0 && ms_match,
        mass_diff_da: round3(diff_da),
        mass_error_ppm: round3(ppm),
        ms_identity_match: ms_match,
        net_compound_mass_mg: round3(net_mg),
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_audit_pass() {
        let rep = audit_lot(&CoaInput {
            batch_id: "CO-2026-01".into(), hplc_purity_pct: 99.2,
            theoretical_mw_da: 1419.55, observed_mw_da: 1419.60,
            nominal_mass_mg: 10.0, net_content_pct: 85.0,
        }).unwrap();
        assert!(rep.passes_analytical_grade);
        assert!(rep.ms_identity_match);
    }
}
