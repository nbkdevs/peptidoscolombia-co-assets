#!/usr/bin/env node
'use strict';
const { planAliquots, serialDilution } = require('./index');
const args = process.argv.slice(2);
if (args.length < 3 || args.includes('--help')) {
  console.log('Usage: vial-aliquot-planner <massMg> <diluentMl> <aliquotVolumeUl> [deadVolumeUl]');
  console.log('       vial-aliquot-planner --serial <initialUgPerMl> <factor> <finalVolumeUl> <steps>');
  process.exit(0);
}
const res = args[0] === '--serial'
  ? serialDilution(Number(args[1]), Number(args[2]), Number(args[3]), parseInt(args[4], 10))
  : planAliquots(Number(args[0]), Number(args[1]), Number(args[2]), args[3] ? Number(args[3]) : 50);
console.log(JSON.stringify(res, null, 2));
