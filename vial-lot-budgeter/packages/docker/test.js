'use strict';
const assert = require('assert');
const { calculateBudget } = require('./core');
const r = calculateBudget({ vials: 10, unitPrice: 433560, mgPerVial: 10, aliquots: 10 });
assert.strictEqual(r.discountPct, 20);
assert.strictEqual(r.netTotal, 3468480);
console.log('docker core tests passed');
