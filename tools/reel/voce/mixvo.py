import json, numpy as np, soundfile as sf
st=json.load(open('vo/starts.json')); sr=44100; dur=67.2
v=np.zeros(int(sr*dur)+sr)
for i,s in enumerate(st):
    a,_=sf.read(f'vo/vo_{i:02d}.wav'); o=int((s+0.25)*sr); v[o:o+len(a)]+=a
v=v[:int(sr*dur)]; v=v/np.abs(v).max()*0.89
sf.write('vo/voce.wav',v,sr); print('ok')
