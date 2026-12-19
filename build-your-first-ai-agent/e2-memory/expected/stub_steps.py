# sim4.py · v4: replay the lesson step by step for real in a scratch copy (/tmp/fa4run/helpdesk-agent), with a real venv folder,
# and save every NEW terminal output to code/expected/08_*.txt. agent.py steps 5-7 import "anthropic" and "dotenv":
# no key or package here, so a tiny stand-in (stubs) is put on PYTHONPATH; no model is ever called in these steps.
import os, shutil, subprocess, sys, json
CODE='/mnt/project-files/review/first-agent-e2/code/'; EXP=CODE+'expected/'
ROOT='/tmp/fa4run/'; SCR=ROOT+'helpdesk-agent/'; STUB=ROOT+'stubs/'
def lines_of(f):
    L=open(CODE+f).read().split('\n'); return L[:-1] if L[-1]=='' else L
MEM=lines_of('memory.py'); AG=lines_of('agent.py')
R=lambda a,b: list(range(a,b+1))
S1=[1,2,3,5,6,7]+R(11,21)
S2=S1+R(22,25)+R(28,35)+[72,73,74]
S3=S2+R(36,40)+[75,77]
S4=S3+R(49,71)
A5=R(1,14); A6=A5+R(15,25); A7=A6+R(26,44); A8=R(1,54)
def build(src,lines): return '\n'.join(src[n-1] for n in sorted(lines))+'\n'
def run(args):
    env=dict(os.environ, PYTHONPATH=STUB)
    r=subprocess.run([sys.executable]+args,cwd=SCR,capture_output=True,text=True,env=env)
    return r.stdout+r.stderr
def files():
    out=[]
    for n in sorted(os.listdir(SCR), key=lambda s: s.lower()):
        if n=='__pycache__': continue
        out.append(n+('/' if os.path.isdir(SCR+n) else ''))
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    shutil.rmtree(ROOT,ignore_errors=True); os.makedirs(SCR); os.makedirs(STUB)
    open(STUB+'anthropic.py','w').write('# stand-in for Claude\'s toolkit (no key here). Never called in steps 5-7.\nclass Anthropic:\n    def __init__(self, *a, **k): pass\n')
    open(STUB+'dotenv.py','w').write('# stand-in for python-dotenv\ndef load_dotenv(*a, **k): return True\n')
    # the starter folder, as the viewer has it after chapter 2
    for f in ('requirements.txt',): shutil.copy(CODE+f,SCR)
    open(SCR+'.env.example','w').write('ANTHROPIC_API_KEY=\n'); open(SCR+'.gitignore','w').write('.env\n.venv/\nmemory.json\n__pycache__/\n')
    shutil.copy(SCR+'.env.example',SCR+'.env')
    subprocess.run([sys.executable,'-m','venv','--without-pip',SCR+'.venv'],check=True)
    out={}
    def mem(lines): open(SCR+'memory.py','w').write(build(MEM,lines))
    def agent(lines): open(SCR+'agent.py','w').write(build(AG,lines))
    mem(S1); out['08_step1_run']=run(['memory.py']); out['08_step1_files']=files()
    mem(S2); out['_s2']=run(['memory.py']); out['08_step2_files']=files()
    mem(S3); out['_s3']=run(['memory.py'])
    mem(S4); out['_s4']=run(['memory.py']); out['08_step4_memory_json']=open(SCR+'memory.json').read()
    agent(A5); out['08_step5_check']=run(['-c','import agent; print(agent.MODEL)'])
    agent(A6); out['08_step6_recall_by_hand']=run(['-c',"import agent; print(agent.run_tool('recall', {'person': 'Ella'}))"])
    out['08_step6_unknown_tool']=run(['-c',"import agent; print(agent.run_tool('fly', {}))"])
    agent(A7); out['08_step7_check']=run(['-c','import agent'])
    agent(A8); assert open(SCR+'agent.py').read()==open(CODE+'agent.py').read(), 'final agent.py differs'
    assert out['_s2']==open(EXP+'07_step2_remember.txt').read(), out['_s2']
    assert out['_s3']==open(EXP+'07_step3_recall.txt').read()
    assert out['_s4']==open(EXP+'07_step4_after_schemas.txt').read()
    for k,v in out.items():
        print('=====',k); print(v,end='')
        if not k.startswith('_'): open(EXP+k+'.txt','w').write(v)
