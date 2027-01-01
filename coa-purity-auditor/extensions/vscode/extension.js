const vscode = require('vscode');
function auditLot(hplcPurityPct, theoreticalMw, observedMw, nominalMg, netPct) {
  const diffDa = observedMw - theoreticalMw;
  const ppm = (Math.abs(diffDa) / theoreticalMw) * 1e6;
  const msMatch = Math.abs(diffDa) <= 1.0 || ppm <= 500;
  const grade = hplcPurityPct >= 98 ? 'Analytical (>=98%)' : hplcPurityPct >= 95 ? 'Standard Research (95-97.9%)' : 'Below Standard (<95%)';
  const netMg = nominalMg * (netPct / 100) * (hplcPurityPct / 100);
  return { grade, passesAnalytical: hplcPurityPct >= 98 && msMatch, diffDa: +diffDa.toFixed(3), ppm: +ppm.toFixed(2), msMatch, netMg: +netMg.toFixed(3) };
}
function activate(context) {
  context.subscriptions.push(vscode.commands.registerCommand('coaPurityAuditor.auditLot', async () => {
    const raw = await vscode.window.showInputBox({ prompt: 'Enter: purityPct, theoreticalDa, observedDa, nominalMg, netContentPct', value: '99.1, 1419.55, 1419.62, 10, 85' });
    if (!raw) return;
    const p = raw.split(',').map(s => Number(s.trim()));
    if (p.length < 5 || p.some(Number.isNaN)) return vscode.window.showErrorMessage('Please provide 5 comma-separated numbers.');
    const r = auditLot(p[0], p[1], p[2], p[3], p[4]);
    vscode.window.showInformationMessage('COA Audit: ' + r.grade + ' | MS ' + (r.msMatch ? 'PASS' : 'CHECK') + ' (' + r.diffDa + ' Da / ' + r.ppm + ' ppm) | Net mass: ' + r.netMg + ' mg');
  }));
}
function deactivate() {}
module.exports = { activate, deactivate, auditLot };
