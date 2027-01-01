export function evaluateStorage({ form, tempC, excursionHours = 0, excursionTempC = 22 }) {
  const baseDays = form === 'lyophilized'
    ? (tempC <= -70 ? 1095 : tempC <= -18 ? 730 : tempC <= 8 ? 180 : 14)
    : (tempC <= -18 ? 90 : tempC <= 8 ? 28 : 2);
  const deltaAbove8 = Math.max(0, excursionTempC - 8);
  const degreeHours = +(deltaAbove8 * Math.max(0, excursionHours)).toFixed(2);
  const penaltyFactor = form === 'lyophilized' ? 0.0015 : 0.015;
  const remainingDays = Math.max(0, Math.round(baseDays * Math.max(0, 1 - degreeHours * penaltyFactor)));
  let status = 'NORMAL';
  if (degreeHours > (form === 'lyophilized' ? 350 : 40)) status = 'REVIEW_REQUIRED';
  else if (degreeHours > (form === 'lyophilized' ? 120 : 12)) status = 'CAUTION';
  return { form, tempC, baseDays, degreeHours, remainingDays, status };
}
