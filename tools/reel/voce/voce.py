import json, subprocess, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/home/user/tts/kokoro-v1.0.onnx','/home/user/tts/voices-v1.0.bin')
S=["Iceland was once covered in trees.",
 "Around eleven thirty, Ari the Wise wrote the Book of the Icelanders.",
 "It tells the story of the island, from the first settlers, around eight seventy.",
 "The page you see is from an eighteen ninety-one printing of his Old Norse text.",
 "And he describes what the settlers found:",
 "At that time, Iceland was covered with trees, between mountain and shore.",
 "There were Christian men here then, whom the Norsemen call papar.",
 "They were Irish monks. They later left, not wanting to live among heathens.",
 "Back then, forests may have covered up to forty percent of the island.",
 "The settlers cut them for timber, fuel and charcoal, and their sheep kept them from growing back.",
 "Today, forests cover about two percent of Iceland.",
 "In twenty twenty-six, Iceland expects to plant more than a million birch seedlings, to bring woodland back.",
 "Would you plant a tree only your grandchildren will see fully grown? Follow Dusty Folios, for more forgotten pages."]
D=[]
for i,s in enumerate(S):
    a,sr=k.create(s,voice='am_michael',speed=1.08,lang='en-us'); sf.write(f'vo/raw_{i:02d}.wav',a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'vo/raw_{i:02d}.wav','-af',
      'rubberband=pitch=0.9:formant=preserved,equalizer=f=140:t=q:w=1:g=3,equalizer=f=3500:t=q:w=1.5:g=-2,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
      '-ar','44100','-ac','1',f'vo/vo_{i:02d}.wav'])
    b,sr2=sf.read(f'vo/vo_{i:02d}.wav'); D.append(len(b)/sr2); print(i,round(D[-1],2),s)
json.dump(D,open('vo/dur.json','w'))
