import 'package:flutter_test/flutter_test.dart';
import 'package:cold_storage_lab_desk/main.dart';

void main() {
  test('evaluateStorage baseline and excursion', () {
    final r1 = evaluateStorage(lyophilized: true, tempC: 4, excursionHours: 0, excursionTempC: 4);
    expect(r1.baseDays, 180);
    expect(r1.status, 'NORMAL');

    final r2 = evaluateStorage(lyophilized: false, tempC: 4, excursionHours: 5, excursionTempC: 24);
    expect(r2.degreeHours, 80.0);
    expect(r2.status, 'REVIEW_REQUIRED');
  });

  testWidgets('renders ColdStorageDeskApp', (tester) async {
    await tester.pumpWidget(const ColdStorageDeskApp());
    expect(find.text('Lab Cold-Storage Desk'), findsOneWidget);
  });
}
