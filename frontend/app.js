const $ = (id) => document.getElementById(id);
const fmt = (n, digits = 3) => Number(n).toFixed(digits);
function message(text, isError=false){const e=$('status');e.textContent=text;e.className='hint'+(isError?' error':'');}
async function initialize(){
  try{
    const r=await fetch('/api/health'); const data=await r.json();
    $('health-pill').textContent=(data.status==='ready'?'● Models verified':'● Models unavailable');
    $('health-pill').classList.toggle('ready',data.status==='ready');
    if(data.status!=='ready') message('Checkpoint verification failed: '+data.error,true);
  }catch(err){$('health-pill').textContent='● API offline';message('Cannot contact backend: '+err.message,true);}
}
for(const id of ['flows','levels','pressures']){
  $(id).addEventListener('change',()=>{$(id+'-name').textContent=$(id).files[0]?.name||'Choose CSV file';});
}
function plot(rows,threshold){
 const svg=$('plot');const w=960,h=245,pad=24;
 const values=rows.map(r=>r.isolation_score);
 const min=Math.min(...values,threshold),max=Math.max(...values,threshold);
 const span=Math.max(max-min,1e-6);const x=i=>pad+i*(w-2*pad)/Math.max(1,values.length-1);
 const y=v=>h-pad-(v-min)/span*(h-2*pad);
 const path=values.map((v,i)=>(i?'L':'M')+x(i).toFixed(2)+' '+y(v).toFixed(2)).join(' ');
 const thresholdY=y(threshold);
 svg.innerHTML=''; const NS='http://www.w3.org/2000/svg';
 function el(tag,attrs){const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);svg.append(n);return n;}
 for(let i=0;i<5;i++){const yy=pad+i*(h-2*pad)/4;el('line',{x1:pad,x2:w-pad,y1:yy,y2:yy,stroke:'#2b4350','stroke-width':'1'});}
 el('line',{x1:pad,x2:w-pad,y1:thresholdY,y2:thresholdY,stroke:'#eecb70','stroke-dasharray':'7 6','stroke-width':'2'});
 el('path',{d:path,fill:'none',stroke:'#4be0ce','stroke-width':'2.4','stroke-linejoin':'round','vector-effect':'non-scaling-stroke'});
}
$('run').addEventListener('click',async()=>{
 const files=['flows','levels','pressures'];
 if(files.some(id=>!$(id).files.length)){message('Select all three SCADA CSV files.',true);return;}
 const start=Number($('start').value),rows=Number($('rows').value);
 if(!Number.isInteger(start)||start<0||!Number.isInteger(rows)||rows<13||rows>1200){message('Start row must be ≥0 and readings 13–1200.',true);return;}
 const data=new FormData();files.forEach(id=>data.append(id,$(id).files[0]));
 const btn=$('run');btn.disabled=true;message('Verifying file schema and running the three saved checkpoints…');
 try{
   const response=await fetch('/api/analyze?start_row='+start+'&rows='+rows,{method:'POST',body:data});
   const result=await response.json();if(!response.ok)throw new Error(typeof result.detail==='string'?result.detail:JSON.stringify(result.detail));
   $('results').hidden=false;
   $('result-summary').textContent=result.observations+' uploaded readings · '+result.scored_observations+' scored · research replay only';
   $('isocount').textContent=result.counts.isolation_alert_points;
   $('robcount').textContent=result.counts.robust_alert_points;
   $('leakvalue').textContent=fmt(result.series.at(-1).estimated_leakage_m3h)+' m³/h';
   plot(result.series,result.thresholds.isolation_forest);
   const body=$('results-body');body.replaceChildren();
   for(const r of result.series.slice(-60).reverse()){
     const tr=document.createElement('tr');
     for(const [str,cls] of [[r.timestamp,''],[fmt(r.isolation_score,5),''],[r.isolation_alert?'FLAG':'—',r.isolation_alert?'yes':'no'],[fmt(r.robust_score,3),''],[fmt(r.estimated_leakage_m3h,3)+' m³/h','']]){
       const td=document.createElement('td');td.textContent=str;if(cls)td.className=cls;tr.append(td);
     }body.append(tr);
   }
   message('Inference complete. Flags are anomalies, NOT confirmed leaks. Showing latest 60 rows.');
   $('results').scrollIntoView({behavior:'smooth',block:'start'});
 }catch(e){message('Unable to analyze: '+e.message,true);}finally{btn.disabled=false;}
});
initialize();
