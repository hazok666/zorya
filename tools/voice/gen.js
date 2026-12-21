const fs=require('fs');const m=require('mespeak');
m.loadConfig(require('mespeak/src/mespeak_config.json'));m.loadVoice(require('mespeak/voices/en/en-us.json'));
const lines=JSON.parse(fs.readFileSync(process.argv[2]));fs.mkdirSync('wav',{recursive:true});
for(const [id,txt] of Object.entries(lines)){const buf=m.speak(txt,{pitch:+(process.env.PITCH||50),speed:140,rawdata:'buffer'});fs.writeFileSync('wav/'+id+'.wav',Buffer.from(buf));console.log(id,buf.byteLength||buf.length);}
