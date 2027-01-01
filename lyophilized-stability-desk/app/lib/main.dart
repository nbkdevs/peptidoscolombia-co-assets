import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const ColdStorageDeskApp());
}

class StorageEval {
  final int baseDays;
  final double degreeHours;
  final int remainingDays;
  final String status;

  const StorageEval({
    required this.baseDays,
    required this.degreeHours,
    required this.remainingDays,
    required this.status,
  });
}

StorageEval evaluateStorage({
  required bool lyophilized,
  required double tempC,
  required double excursionHours,
  required double excursionTempC,
}) {
  final baseDays = lyophilized
      ? (tempC <= -70 ? 1095 : tempC <= -18 ? 730 : tempC <= 8 ? 180 : 14)
      : (tempC <= -18 ? 90 : tempC <= 8 ? 28 : 2);
  final deltaAbove8 = excursionTempC > 8 ? (excursionTempC - 8) : 0.0;
  final degreeHours = ((deltaAbove8 * (excursionHours < 0 ? 0 : excursionHours)) * 100).round() / 100.0;
  final penalty = lyophilized ? 0.0015 : 0.015;
  final factor = (1.0 - degreeHours * penalty).clamp(0.0, 1.0);
  final remainingDays = (baseDays * factor).round();
  final String status;
  if (degreeHours > (lyophilized ? 350 : 40)) {
    status = 'REVIEW_REQUIRED';
  } else if (degreeHours > (lyophilized ? 120 : 12)) {
    status = 'CAUTION';
  } else {
    status = 'NORMAL';
  }
  return StorageEval(
    baseDays: baseDays,
    degreeHours: degreeHours,
    remainingDays: remainingDays,
    status: status,
  );
}

class ColdStorageDeskApp extends StatelessWidget {
  const ColdStorageDeskApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Lab Cold-Storage Desk',
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF0E7490),
        brightness: Brightness.dark,
      ),
      home: const DeskHome(),
    );
  }
}

class DeskHome extends StatefulWidget {
  const DeskHome({super.key});

  @override
  State<DeskHome> createState() => _DeskHomeState();
}

class _DeskHomeState extends State<DeskHome> {
  bool _lyophilized = true;
  final _tempCtrl = TextEditingController(text: '4');
  final _exHoursCtrl = TextEditingController(text: '2');
  final _exTempCtrl = TextEditingController(text: '22');

  @override
  void dispose() {
    _tempCtrl.dispose();
    _exHoursCtrl.dispose();
    _exTempCtrl.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final res = evaluateStorage(
      lyophilized: _lyophilized,
      tempC: double.tryParse(_tempCtrl.text) ?? 4.0,
      excursionHours: double.tryParse(_exHoursCtrl.text) ?? 0.0,
      excursionTempC: double.tryParse(_exTempCtrl.text) ?? 22.0,
    );

    return Scaffold(
      appBar: AppBar(title: const Text('Lab Cold-Storage Desk')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          SegmentedButton<bool>(
            segments: const [
              ButtonSegment(value: true, label: Text('Lyophilized')),
              ButtonSegment(value: false, label: Text('Reconstituted')),
            ],
            selected: {_lyophilized},
            onSelectionChanged: (s) => setState(() => _lyophilized = s.first),
          ),
          const SizedBox(height: 14),
          TextField(
            controller: _tempCtrl,
            keyboardType: const TextInputType.numberWithOptions(signed: true, decimal: true),
            decoration: const InputDecoration(labelText: 'Storage Temp (C)', border: OutlineInputBorder()),
            onChanged: (_) => setState(() {}),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: _exHoursCtrl,
            keyboardType: const TextInputType.numberWithOptions(decimal: true),
            decoration: const InputDecoration(labelText: 'Excursion Duration (hours)', border: OutlineInputBorder()),
            onChanged: (_) => setState(() {}),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: _exTempCtrl,
            keyboardType: const TextInputType.numberWithOptions(signed: true, decimal: true),
            decoration: const InputDecoration(labelText: 'Peak Excursion Temp (C)', border: OutlineInputBorder()),
            onChanged: (_) => setState(() {}),
          ),
          const SizedBox(height: 18),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Baseline Window: ${res.baseDays} days', style: Theme.of(context).textTheme.titleMedium),
                  const SizedBox(height: 6),
                  Text('Excursion Load: ${res.degreeHours} deg-h'),
                  const SizedBox(height: 6),
                  Text('Adjusted Window: ${res.remainingDays} days'),
                  const SizedBox(height: 6),
                  Text('Status: ${res.status}', style: const TextStyle(fontWeight: FontWeight.bold)),
                ],
              ),
            ),
          ),
          const SizedBox(height: 16),
          const Text(
            'For laboratory research use only. Not medical advice.\nReference: https://www.peptidoscolombia.co/',
            style: TextStyle(fontSize: 12, color: Colors.grey),
          ),
        ],
      ),
    );
  }
}
