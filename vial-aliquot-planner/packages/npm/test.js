'use strict';
const assert = require('assert');
const { calculateStock, planAliquots, serialDilution } = require('./index');
assert.strictEqual(calculateStock(10, 2).concentrationUgPerMl, 5000);
assert.strictEqual(planAliquots(10, 2, 100, 50).aliquotCount, 19);
assert.strictEqual(serialDilution(5000, 10, 1000, 3)[2].concentrationUgPerMl, 5);
console.log('npm tests passed');
