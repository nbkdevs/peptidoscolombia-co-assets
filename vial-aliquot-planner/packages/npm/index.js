'use strict';
function round4(n) { return Math.round(n * 10000) / 10000; }
function calculateStock(massMg, diluentMl) {
  if (!(massMg > 0) || !(diluentMl > 0)) throw new RangeError('massMg and diluentMl must be positive numbers');
  const concentrationMgPerMl = massMg / diluentMl;
  return { massMg: round4(massMg), diluentMl: round4(diluentMl), concentrationMgPerMl: round4(concentrationMgPerMl), concentrationUgPerMl: round4(concentrationMgPerMl * 1000) };
}
function planAliquots(massMg, diluentMl, aliquotVolumeUl, deadVolumeUl = 50) {
  const stock = calculateStock(massMg, diluentMl);
  if (!(aliquotVolumeUl > 0) || deadVolumeUl < 0) throw new RangeError('aliquotVolumeUl must be > 0 and deadVolumeUl >= 0');
  const usableUl = diluentMl * 1000 - deadVolumeUl;
  if (usableUl < aliquotVolumeUl) throw new RangeError('Usable volume is smaller than one aliquot');
  const aliquotCount = Math.floor(usableUl / aliquotVolumeUl);
  return { ...stock, aliquotCount, aliquotVolumeUl: round4(aliquotVolumeUl), massPerTubeUg: round4(stock.concentrationUgPerMl * (aliquotVolumeUl / 1000)), usableVolumeUl: round4(usableUl), deadVolumeUl: round4(deadVolumeUl), residualUl: round4(usableUl - aliquotCount * aliquotVolumeUl) };
}
function serialDilution(initialUgPerMl, factor, finalVolumeUl, steps) {
  if (!(initialUgPerMl > 0) || !(factor > 1) || !(finalVolumeUl > 0) || !Number.isInteger(steps) || steps < 1 || steps > 24) throw new RangeError('Invalid serial dilution parameters');
  const transferUl = finalVolumeUl / factor, diluentUl = finalVolumeUl - transferUl, out = [];
  let cumulativeFactor = 1;
  for (let i = 1; i <= steps; i++) {
    cumulativeFactor *= factor;
    out.push({ step: i, cumulativeFactor: round4(cumulativeFactor), transferUl: round4(transferUl), diluentUl: round4(diluentUl), concentrationUgPerMl: round4(initialUgPerMl / cumulativeFactor) });
  }
  return out;
}
module.exports = { calculateStock, planAliquots, serialDilution };
