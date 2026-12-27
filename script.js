const RUNNER=`
import sys,io,os,ast,types,builtins,random,json,shutil
class Need(BaseException): pass
def run(src,answers,seed,types_):
    a=json.loads(answers); t=json.loads(types_); out=io.StringIO(); need=[None]; i=[0]
    def take(prompt,kind,echo=True):
        if need[0]: raise Need()
        if i[0]<len(a):
            v=a[i[0]]; i[0]+=1
            if echo: out.write(v+"\\n")
            return v
        need[0]={"prompt":prompt,"kind":kind}; raise Need()
    def inp(p=""):
        line=sys._getframe(1).f_lineno
        out.write(str(p)); return take(str(p),t.get(str(line),"text"))
    def getch(): last=[l for l in out.getvalue().split("\\n") if l.strip()]; return take(last[-1].strip() if last else "Press a key","key").encode()[:1] or b"\\r"
    m=types.ModuleType("msvcrt"); m.getch=getch; m.getche=getch; sys.modules["msvcrt"]=m
    def system(c):
        if c in("cls","clear"): out.write("\\n──────── new screen ────────\\n")
        return 0
    os.system=system
    shutil.rmtree("/w",True)
    if os.path.exists("/saved"): shutil.copytree("/saved","/w")
    else: os.makedirs("/w")
    os.chdir("/w"); random.seed(seed)
    tree=ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n,ast.ExceptHandler) and n.type is None: n.type=ast.Name("Exception",ast.Load())
    ast.fix_missing_locations(tree)
    old=(sys.stdout,builtins.input); sys.stdout=out; builtins.input=inp
    err=""
    try: exec(compile(tree,"program","exec"),{"__name__":"__main__"})
    except (Need,SystemExit): pass
    except RecursionError: err="The program repeated too many times."
    except BaseException as e: err=type(e).__name__+": "+str(e)
    finally: sys.stdout,builtins.input=old
    os.chdir("/")
    if not need[0]:
        shutil.rmtree("/saved",True); shutil.copytree("/w","/saved")
    return json.dumps({"out":out.getvalue(),"need":need[0],"err":err})
`;
const KINDS={int:["Whole number (int)","e.g. 25"],float:["Decimal number (float)","e.g. 12.5"],text:["Text (string)","type any text"],ints:["Whole numbers separated by spaces","e.g. 4 8 15"],key:["Single key","e.g. 1 or y"]};
const $=id=>document.getElementById(id);let cur=0,answers=[],seed=1,need=null,py;
function show(i){cur=i;const p=P[i];$('title').textContent=p.title;$('file').textContent=p.file;$('no').textContent=p.no;$('code').replaceChildren(...p.code.split('\n').map(l=>{const s=document.createElement('span');s.textContent=l;return s}));reset();draw()}
function reset(){answers=[];need=null;$('ask').hidden=true;$('out').textContent='Select Run to execute this program.';$('status').textContent='READY'}
function draw(){const q=$('find').value.toLowerCase();$('list').replaceChildren(...P.map((p,i)=>{const b=document.createElement('button');b.textContent=p.no+'  '+p.title;b.className=i==cur?'on':'';b.hidden=!b.textContent.toLowerCase().includes(q);b.onclick=()=>show(i);return b}))}
let loading;function boot(){return loading??=loadPyodide().then(x=>{x.runPython(RUNNER);return x}).catch(e=>{loading=null;throw e})}
async function step(){
 const i=cur;$('run').disabled=true;$('ask').hidden=true;
 try{if(!py){$('out').textContent='Loading Python (first run takes a few seconds)…';py=await boot()}
  if(i!=cur)return;
  const f=py.globals.get('run');const r=JSON.parse(f(P[i].code,JSON.stringify(answers),seed,JSON.stringify(P[i].types)));f.destroy();
  $('out').textContent=r.out+(r.err?'\n'+r.err:r.need?'':'\n\n— Program finished —');$('out').scrollTop=1e6;
  need=r.need;$('status').textContent=need?'WAITING FOR INPUT':r.err?'ERROR':'FINISHED';if(need){const k=KINDS[need.kind];$('ask').hidden=false;$('type').textContent=k[0];$('q').textContent=need.prompt;$('val').value='';$('val').placeholder=k[1];$('err').textContent='';$('val').focus()}
 }catch(e){$('out').textContent='Could not run Python. Check your internet connection and try again.\n'+e.message}
 finally{$('run').disabled=false}}
$('ask').onsubmit=e=>{e.preventDefault();let v=$('val').value;const k=need.kind;
 const bad=k=='int'&&!/^\s*[+-]?\d+\s*$/.test(v)||k=='float'&&(!v.trim()||isNaN(v))||k=='ints'&&!/^\s*-?\d+(\s+-?\d+)*\s*$/.test(v)||k=='key'&&v.length>1;
 if(bad){$('err').textContent='Please enter: '+KINDS[k][0];return}answers.push(v);step()};
$('run').onclick=()=>{answers=[];seed=Date.now()%1e6;step()};
$('stop').onclick=reset;$('find').oninput=draw;
$('copy').onclick=()=>navigator.clipboard.writeText(P[cur].code).then(()=>{$('copy').textContent='Copied';setTimeout(()=>$('copy').textContent='COPY CODE ↗',1200)});
show(0);
$('cards').replaceChildren(...P.map((p,i)=>{const c=document.createElement('button'),n=document.createElement('b');n.textContent=p.no;c.append(n,p.title);c.onclick=()=>{show(i);$('work').scrollIntoView()};return c}));
