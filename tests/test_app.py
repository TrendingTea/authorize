import os,tempfile,importlib

def make_app(monkeypatch):
 fd,path=tempfile.mkstemp(suffix='.sqlite3'); os.close(fd); monkeypatch.setenv('AUTHORIZE_DB',path); import app; importlib.reload(app); app.app.config.update(TESTING=True); return app.app,path

def test_health(monkeypatch):
 app,path=make_app(monkeypatch); r=app.test_client().get('/health'); assert r.status_code==200; assert r.json['product']=='AuthorIZE'; os.unlink(path)

def test_flow(monkeypatch):
 app,path=make_app(monkeypatch); c=app.test_client(); r=c.post('/works',data={'title':'The Attribution Layer'},follow_redirects=False); wid=r.headers['Location'].rsplit('/',1)[-1]; assert c.post(f'/works/{wid}/revision',data={'content':'Chapter one.','contributor':'Andrew'}).status_code==302; assert c.post(f'/works/{wid}/ac',data={'contributor':'Andrew','type':'prompt','note':'Authored provenance prompt','prompt':'Describe modern authorship.','storage_mode':'digest'}).status_code==302; data=c.get(f'/api/works/{wid}').json; assert len(data['revisions'])==2; assert any(x['contribution_type']=='prompt' for x in data['contributions']); os.unlink(path)
