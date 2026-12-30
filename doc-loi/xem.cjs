const {chromium}=require('playwright'),assert=require('assert');
(async()=>{
 const b=await chromium.launch({channel:'chrome'});
 try{
 for(let width of [360,1280]){
 let p=await b.newPage({viewport:{width,height:850},colorScheme:width==360?'dark':'light'});
 let n=0;
 p.on('request',r=>{if(r.url().endsWith('.mp4'))n++});
 const u=process.argv[2]+'/gioi-thieu/#video-gioi-thieu';
 const resp=await p.goto(u,{waitUntil:'domcontentloaded'});assert.equal(resp.status(),200);
 await p.evaluate(()=>document.fonts.ready);await p.waitForSelector('#video-gioi-thieu video',{timeout:9000});
 assert.equal(n,0);
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('video').clientWidth<=innerWidth));
 const r=await p.evaluate(async()=>{
 const v=document.querySelector('video');
 v.muted=true;v.textTracks[0].mode='showing';
 await v.play();
 const wait=async check=>{for(let i=0;i<100;i++){if(check())return;await new Promise(r=>setTimeout(r,100))}throw Error([v.currentTime,v.duration,v.readyState,v.paused,v.error?.message,v.seeking,v.textTracks[0].cues?.length].join(' '))};
 await wait(()=>v.currentTime>0.9&&v.textTracks[0].cues?.length==9);
 const a=v.webkitAudioDecodedByteCount;
 v.currentTime=58;
 await wait(()=>!v.seeking&&v.currentTime>58.4);
 v.pause();return [v.videoWidth,v.videoHeight,v.duration,a,v.textTracks[0].cues.length,v.error?.code||0]});
 console.log(width,...r);assert(r[3]>0&&r[5]===0&&r[0]===1280&&r[2]===64);
 if(process.argv[3])await p.locator('#video-gioi-thieu').screenshot({path:'check/film'+width+'.png'});
 await p.close()
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})