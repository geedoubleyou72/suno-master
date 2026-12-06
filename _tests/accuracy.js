// Runs Forge's built-in analyzer (pulled straight from suno-forge.html) on every audio file in a folder.
// Usage: node accuracy.js "<folder>"   — needs ffmpeg on PATH. If <folder>/truth.json exists, scores against it.
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const html=fs.readFileSync(path.join(__dirname,'..','suno-forge.html'),'utf8');const m=html.match(/<script type="text\/plain" id="fdspSrc">\n([\s\S]*?)<\/script>/);
if(!m){console.error('Engine not found in suno-forge.html');process.exit(1)}const forgeAnalyze=new Function(m[1]+';return forgeAnalyze')();
const dir=process.argv[2]||'.';const truth=fs.existsSync(path.join(dir,'truth.json'))?JSON.parse(fs.readFileSync(path.join(dir,'truth.json'))):{};let ok=0,n=0;
for(const f of fs.readdirSync(dir).filter(f=>/\.(wav|mp3|flac|ogg|m4a|opus)$/i.test(f))){
  let buf;try{buf=execFileSync('ffmpeg',['-loglevel','error','-i',path.join(dir,f),'-f','f32le','-ac','2','-ar','22050','-'],{maxBuffer:1<<30})}catch(e){console.log(`${f}: can't decode`);continue}
  const a=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4),L=new Float32Array(a.length/2),R=new Float32Array(a.length/2);for(let i=0;i<L.length;i++){L[i]=a[2*i];R[i]=a[2*i+1]}
  let r;try{r=forgeAnalyze([L,R],22050)}catch(e){console.log(`${f}: ${e.code||e.message}`);continue}
  const p=r.chords.progression.map(q=>q.bars.join(' – ')).join('  +  ');let line=`${f}\n  key ${r.key.name} (${Math.round(r.key.confidence*100)}%) · ${r.tempo.bpm.toFixed(1)} BPM · ${r.meter.time} · ${p||'no loop'} · ${r.loudness.lufs.toFixed(1)} LUFS`;
  const t=truth[f];if(t){n++;const k=r.key.name===t.key,b=Math.abs(r.tempo.bpm-t.bpm)/t.bpm<.03||Math.abs(r.tempo.bpm*2-t.bpm)/t.bpm<.03||Math.abs(r.tempo.bpm/2-t.bpm)/t.bpm<.03;if(k&&b)ok++;line+=`\n  truth: ${t.key} · ${t.bpm} BPM → key ${k?'OK':'WRONG'} · tempo ${b?'OK':'WRONG'}`}
  console.log(line)}
if(n)console.log(`\n${ok}/${n} songs with key and tempo right (kill rule: stop auto-fill if fewer than half)`);
