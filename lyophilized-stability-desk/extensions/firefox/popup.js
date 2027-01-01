'use strict';
function run(){
  const form=document.getElementById('form').value,tempC=parseFloat(document.getElementById('tempC').value)||4,exH=Math.max(0,parseFloat(document.getElementById('exH').value)||0),exT=parseFloat(document.getElementById('exT').value)||22;
  const base=form==='lyophilized'?(tempC<=-70?1095:tempC<=-18?730:tempC<=8?180:14):(tempC<=-18?90:tempC<=8?28:2);
  const degH=+(Math.max(0,exT-8)*exH).toFixed(2);
  const rem=Math.max(0,Math.round(base*Math.max(0,1-degH*(form==='lyophilized'?0.0015:0.015))));
  const st=degH>(form==='lyophilized'?350:40)?'REVIEW_REQUIRED':degH>(form==='lyophilized'?120:12)?'CAUTION':'NORMAL';
  document.getElementById('out').innerHTML=[['Baseline',base+' days'],['Excursion',degH+' deg·h'],['Adjusted',rem+' days'],['Status',st]].map(function(x){return '<div class="box"><span>'+x[0]+'</span><strong>'+x[1]+'</strong></div>';}).join('');
}
document.querySelectorAll('input,select').forEach(function(e){e.addEventListener('input',run);});run();
