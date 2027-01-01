import json,sys,base64,urllib.request,time,wave
def tts(prompt,voice,out,model='gemini-3.8-flash-tts'):
    body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["AUDIO"],
      "speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    for a in range(8):
        req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
            data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':'dummy'})
        try:
            d=json.load(urllib.request.urlopen(req,timeout=120))
            p=d['candidates'][0]['content']['parts'][0]['inlineData']
            pcm=base64.b64decode(p['data']); rate=int(p['mimeType'].split('rate=')[1].split(';')[0]) if 'rate=' in p['mimeType'] else 24000
            with wave.open(out,'w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(pcm)
            return True
        except urllib.error.HTTPError as e:
            msg=e.read().decode()[:3000]; print('HTTP',e.code,msg,file=sys.stderr)
            if e.code in (429,500,503): time.sleep(min(65,15*(a+1))); continue
            return False
        except Exception as e: print('ERR',e,file=sys.stderr); time.sleep(10)
    return False
if __name__=='__main__': print(tts(sys.argv[1],sys.argv[2],sys.argv[3]))
