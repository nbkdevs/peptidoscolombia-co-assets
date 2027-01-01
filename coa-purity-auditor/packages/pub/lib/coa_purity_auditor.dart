/// Offline laboratory Certificate of Analysis (COA) lot record auditor.
/// For laboratory research use only. Not medical advice.
library coa_purity_auditor;

class CoaAuditReport {
  final String batchId;
  final String purityGrade;
  final bool passesAnalyticalGrade;
  final double massDiffDa;
  final double massErrorPpm;
  final bool msIdentityMatch;
  final double netCompoundMassMg;

  const CoaAuditReport({
    required this.batchId,
    required this.purityGrade,
    required this.passesAnalyticalGrade,
    required this.massDiffDa,
    required this.massErrorPpm,
    required this.msIdentityMatch,
    required this.netCompoundMassMg,
  });
}

double _r3(double v) => (v * 1000).round() / 1000.0;

CoaAuditReport auditCoaLot({
  required String batchId,
  required double hplcPurityPct,
  required double theoreticalMwDa,
  required double observedMwDa,
  required double nominalMassMg,
  double netContentPct = 85.0,
}) {
  if (batchId.trim().isEmpty) throw ArgumentError('batchId must not be empty');
  if (hplcPurityPct < 0 || hplcPurityPct > 100) throw RangeError('hplcPurityPct out of range');
  if (theoreticalMwDa <= 0 || observedMwDa <= 0 || nominalMassMg <= 0) throw RangeError('values must be positive');
  if (netContentPct < 0 || netContentPct > 100) throw RangeError('netContentPct out of range');

  final diffDa = observedMwDa - theoreticalMwDa;
  final ppm = (diffDa.abs() / theoreticalMwDa) * 1000000.0;
  final msMatch = diffDa.abs() <= 1.0 || ppm <= 500.0;
  final grade = hplcPurityPct >= 98.0 ? 'Analytical (>=98%)' : hplcPurityPct >= 95.0 ? 'Standard Research (95-97.9%)' : 'Below Standard (<95%)';
  final netMg = nominalMassMg * (netContentPct / 100.0) * (hplcPurityPct / 100.0);

  return CoaAuditReport(
    batchId: batchId.trim(),
    purityGrade: grade,
    passesAnalyticalGrade: hplcPurityPct >= 98.0 && msMatch,
    massDiffDa: _r3(diffDa),
    massErrorPpm: _r3(ppm),
    msIdentityMatch: msMatch,
    netCompoundMassMg: _r3(netMg),
  );
}
