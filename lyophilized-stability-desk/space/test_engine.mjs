import assert from 'node:assert/strict';
import { evaluateStorage } from './engine.js';
const r1 = evaluateStorage({ form: 'lyophilized', tempC: 4, excursionHours: 0, excursionTempC: 4 });
assert.equal(r1.baseDays, 180);
assert.equal(r1.status, 'NORMAL');
const r2 = evaluateStorage({ form: 'reconstituted', tempC: 4, excursionHours: 5, excursionTempC: 24 });
assert.equal(r2.degreeHours, 80);
assert.equal(r2.status, 'REVIEW_REQUIRED');
console.log('HF space engine tests passed');
