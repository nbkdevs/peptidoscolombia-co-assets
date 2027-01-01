'use strict';
function discountRate(vials) {
  if (!Number.isInteger(vials) || vials < 1) throw new RangeError('vials must be integer >= 1');
  return vials >= 10 ? 0.20 : vials >= 5 ? 0.15 : 0.0;
}
function calculateBudget({ vials, unitPrice, mgPerVial, aliquots = 10 }) {
  if (!(unitPrice > 0) || !(mgPerVial > 0) || !(aliquots >= 1)) throw new RangeError('positive values required');
  const rate = discountRate(vials), listTotal = vials * unitPrice, savings = listTotal * rate, netTotal = listTotal - savings;
  const totalMg = vials * mgPerVial, totalAliquots = vials * aliquots;
  const nextTier = vials < 5 ? { vialsNeeded: 5 - vials, tierPct: 15 } : vials < 10 ? { vialsNeeded: 10 - vials, tierPct: 20 } : null;
  return { vials, discountPct: Math.round(rate * 100), listTotal: +listTotal.toFixed(2), savings: +savings.toFixed(2), netTotal: +netTotal.toFixed(2), effectiveUnitPrice: +(netTotal / vials).toFixed(2), totalMg: +totalMg.toFixed(3), costPerMg: +(netTotal / totalMg).toFixed(2), costPerAliquot: +(netTotal / totalAliquots).toFixed(2), nextTier };
}
module.exports = { discountRate, calculateBudget };
