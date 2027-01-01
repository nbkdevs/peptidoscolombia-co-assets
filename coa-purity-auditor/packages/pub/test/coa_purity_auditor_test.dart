import 'package:coa_purity_auditor/coa_purity_auditor.dart';
import 'package:test/test.dart';

void main() {
  test('analytical grade passes', () {
    final rep = auditCoaLot(batchId: 'CO-2026-01', hplcPurityPct: 99.2, theoreticalMwDa: 1419.55, observedMwDa: 1419.60, nominalMassMg: 10.0, netContentPct: 85.0);
    expect(rep.passesAnalyticalGrade, isTrue);
    expect(rep.msIdentityMatch, isTrue);
  });
}
