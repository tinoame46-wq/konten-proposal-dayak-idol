import json,sys,base64,urllib.request,time
def stt(path):
    b=base64.b64encode(open(path,'rb').read()).decode()
    body={"contents":[{"parts":[{"text":"Transcribe this audio verbatim. Output only the text."},{"inlineData":{"mimeType":"audio/wav","data":b}}]}]}
    for a in range(10):
        m=['gemini-3.5-flash','gemini-3-flash-preview'][a%2]
        req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':'dummy'})
        try: return json.load(urllib.request.urlopen(req,timeout=120))['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception as e: time.sleep(5*(a+1))
    return '?'
if __name__=='__main__':
    for p in sys.argv[1:]: print(p,'=>',stt(p))
