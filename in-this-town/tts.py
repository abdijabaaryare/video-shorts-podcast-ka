import sys,os,re,sherpa_onnx as so,soundfile as sf,numpy as np
# Kokoro si aamusnaan ah ayuu u boodaa erayada aan lexicon-ka ku jirin. lex_add.txt ku dar ereyga oo IPA leh.
M='models/kokoro-multi-lang-v1_0/';H=os.path.dirname(os.path.abspath(__file__));LEX='lex.txt'
def lexicon():
    if not os.path.exists(LEX):open(LEX+'.%d'%os.getpid(),'w').write(open(M+'lexicon-us-en.txt').read().rstrip('\n')+'\n'+open(H+'/lex_add.txt').read());os.replace(LEX+'.%d'%os.getpid(),LEX)
    return {l.split(' ',1)[0].lower() for l in open(LEX) if l.strip()}
def check(path='script.txt'):
    K=lexicon();bad=sorted({w for l in open(path) if l.count('|')>1 for w in re.findall(r"[a-z]+(?:'[a-z]+)?",l.split('|',2)[2].lower()) if w not in K})
    if bad:sys.exit('Erayo aan lexicon-ka ku jirin (codku wuu boodi lahaa): '+', '.join(bad))
def eng(n=1):
    check();return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=M+'model.onnx',voices=M+'voices.bin',tokens=M+'tokens.txt',data_dir=M+'espeak-ng-data',lexicon=LEX),num_threads=n)))
