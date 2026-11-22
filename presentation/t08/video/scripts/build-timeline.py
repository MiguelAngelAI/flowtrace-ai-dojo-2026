import json,wave
from pathlib import Path
project=Path(__file__).resolve().parents[1]
shots=json.loads((project/'scenes.json').read_text(encoding='utf-8'))
output_newline='\n' if any(s.get('audio_directory')=='audio-elevenlabs' for s in shots) else None
shots[4]['focus']='understand';shots[5]['focus']='inventory'
(project/'scenes.json').write_text(json.dumps(shots,indent=2)+'\n',encoding='utf-8',newline=output_newline)
parts=["import {AbsoluteFill,Composition,Sequence,staticFile,useVideoConfig} from 'remotion';","import {Audio} from '@remotion/media';","import {Shot} from './Shot';","import {BasicCaptions} from './basic-captions.element';","export const FlowTraceFilm=()=>{const {fps}=useVideoConfig();return <AbsoluteFill style={{backgroundColor:'#09111d'}}>" ]
allcaptions=[];srt=[];counter=0
for s in shots:
 audio_directory=s.get('audio_directory','audio')
 assert audio_directory in ('audio','audio-elevenlabs','audio-public'),'Unsupported narration directory'
 words=json.loads((project/f'public/{audio_directory}/{s["id"]}.words.json').read_text(encoding='utf-8-sig'))
 with wave.open(str(project/f'public/{audio_directory}/{s["id"]}.wav')) as w:audio_ms=w.getnframes()/w.getframerate()*1000
 assert audio_ms < s['duration']*1000,(s['id'],audio_ms)
 captions=[]
 for i,word in enumerate(words):
  start=round(word['StartMs'],3);end=round(word.get('EndMs',words[i+1]['StartMs'] if i+1<len(words) else audio_ms),3)
  assert 0<=start<end<=round(audio_ms,3),(s['id'],word)
  captions.append({'text':(' ' if i else '')+word['Text'],'startMs':start,'endMs':end,'timestampMs':None,'confidence':None})
 allcaptions.append({'scene':s['id'],'audio_ms':audio_ms,'captions':captions})
 parts.append(f"<Sequence name={json.dumps(s['chapter'])} from={{{s['start']} * fps}} durationInFrames={{{s['duration']} * fps}}>")
 parts.append(f"<Shot name={json.dumps(s['title'])} title={json.dumps(s['title'])} chapter={json.dumps(s['chapter'])} image={{staticFile({json.dumps('captures/'+s['image'])})}} mode={json.dumps(s['focus'])}/>")
 parts.append(f"<Audio name=\"English narration {s['id']}\" src={{staticFile('{audio_directory}/{s['id']}.wav')}}/>")
 parts.append('<BasicCaptions name="English subtitles" width={1500} style={{position:"absolute",left:210,bottom:60,scale:0.65,transformOrigin:"center bottom"}} combineTokensWithinMilliseconds={2300} captions={'+json.dumps(captions)+'}/>')
 parts.append('</Sequence>')
 for j in range(0,len(captions),7):
  chunk=captions[j:j+7];counter+=1
  def fmt(ms):
   x=round(ms);return f'{x//3600000:02}:{x//60000%60:02}:{x//1000%60:02},{x%1000:03}'
  srt.append(f"{counter}\n{fmt(s['start']*1000+chunk[0]['startMs'])} --> {fmt(s['start']*1000+chunk[-1]['endMs'])}\n{''.join(c['text'] for c in chunk).strip()}\n")
parts.append('</AbsoluteFill>};')
frames=(shots[-1]['start']+shots[-1]['duration'])*30
parts.append(f'export const MyComposition=()=> <Composition id="FlowTraceDemo" component={{FlowTraceFilm}} durationInFrames={{{frames}}} fps={{30}} width={{1920}} height={{1080}}/>;')
(project/'src/Composition.tsx').write_text('\n'.join(parts)+'\n',encoding='utf-8',newline=output_newline);(project/'captions.json').write_text(json.dumps(allcaptions,indent=2)+'\n',encoding='utf-8',newline=output_newline);(project/'subtitles.srt').write_text('\n'.join(srt),encoding='utf-8',newline=output_newline)
print('Validated captions and complete narration in all10 scenes;',frames,'frames.')
