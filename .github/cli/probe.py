import concurrent.futures, json, os, subprocess, sys, threading
from pathlib import Path
from qmt.acquire.share_session import open_session, QuarkDrive
from maintenance import quark
folder,version=Path(sys.argv[1]).resolve(),sys.argv[2]
quark.verify(folder,version)
cli=str(folder/quark.CLI)
assert subprocess.check_output(['node',cli,'--version'],text=True).strip().split("-",1)[0]==version
for cmd in ['share-detail','browse']:
    subprocess.run(['node',cli,cmd,'--help'],check=True,stdout=subprocess.DEVNULL)
os.environ['NODE_OPTIONS']='--require='+str(Path(__file__).resolve().with_name('mock.cjs'))
drive=QuarkDrive(cli)
session=open_session(drive,threading.Event())
assert session
def read(n):
    return session._request(dict(url='https://pan.quark.cn/s/demo'+str(n%2),fid=str(n//2),size=50,page=1),6)
try:
    pid=session.proc.pid
    assert read(0)['files'][0]['fid']=='100'
    assert read(1)['files'][0]['fid']=='100'
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        assert [x['files'][0]['fid'] for x in pool.map(read,range(2,10))]==[str(i//2) for i in range(2,10)]
    for _ in range(2):
        assert session.drive_request(['browse','--parent-fid','0'],5)['data']['file_list'][0]['fid']=='100'
    assert session._request(dict(op='subtitles',ids=['9'],sizes={'sample.srt':3}),5)['data']==[['9','sample.srt','c3Vi']]
    assert pid==session.proc.pid
finally:
    session.close()
assert session.proc.wait(timeout=5)==0
counts=json.loads(Path('counts.json').read_text())
assert counts==dict(init=1,browser=1,root=2,pages=8)
print(version,'single worker, synthetic SDK:',counts,'subtitle OK')

