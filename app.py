import os
from flask import Flask,jsonify,redirect,render_template,request,url_for
from author_db import Store
app=Flask(__name__); os.makedirs('instance',exist_ok=True); store=Store(os.environ.get('AUTHORIZE_DB','instance/authorize.sqlite3'))
@app.get('/')
def home(): return render_template('index.html',works=store.works())
@app.post('/works')
def create_work():
 title=(request.form.get('title') or '').strip()
 if not title:return 'title required',400
 wid=store.create_work(title); rid,_=store.save_revision(wid,''); store.add_ac(wid,rid,'system','work_created','Work initialized','automated_tool'); return redirect(url_for('workspace',wid=wid))
@app.get('/works/<wid>')
def workspace(wid):
 data=store.get_work(wid)
 if not data:return 'not found',404
 return render_template('workspace.html',data=data,latest=data['revisions'][0] if data['revisions'] else None)
@app.post('/works/<wid>/revision')
def revision(wid):
 rid,v=store.save_revision(wid,request.form.get('content','')); store.add_ac(wid,rid,request.form.get('contributor','author'),'revision',f'Saved manuscript revision v{v}'); return redirect(url_for('workspace',wid=wid))
@app.post('/works/<wid>/ac')
def ac(wid):
 data=store.get_work(wid); latest=data['revisions'][0] if data and data['revisions'] else None
 if not latest:return 'revision required',400
 ctype=request.form.get('type','edit'); cid=store.add_ac(wid,latest['id'],request.form.get('contributor','author'),ctype,request.form.get('note',''))
 if ctype=='prompt':store.add_prompt(cid,request.form.get('prompt',''),request.form.get('storage_mode','full'))
 return redirect(url_for('workspace',wid=wid))
@app.post('/works/<wid>/agent/<role>')
def agent(wid,role):
 data=store.get_work(wid); latest=data['revisions'][0] if data['revisions'] else None; suggestions={'critic':'Clarify where provenance ends and legal ownership analysis begins.','proofreader':'Review sentence length, punctuation consistency, and undefined terms before release.','coauthor':'Consider a section linking a prompt event to a later human-edited revision.'}
 if role not in suggestions:return 'unknown role',404
 store.add_ac(wid,latest['id'],f'authorize-{role}',role,suggestions[role],'software_agent'); return redirect(url_for('workspace',wid=wid))
@app.post('/works/<wid>/approve')
def approve(wid):
 data=store.get_work(wid); latest=data['revisions'][0] if data['revisions'] else None
 if not latest:return 'revision required',400
 store.approve(wid,latest['id'],request.form.get('approver','publisher')); return redirect(url_for('workspace',wid=wid))
@app.post('/works/<wid>/edition')
def edition(wid): store.add_edition(wid,request.form.get('format','paperback'),request.form.get('identifier') or None); return redirect(url_for('workspace',wid=wid))
@app.get('/works/<wid>/cv.txt')
def cv(wid):
 data=store.get_work(wid)
 if not data:return 'not found',404
 by={}
 for e in data['contributions']:by.setdefault(e['contributor_id'],[]).append(e)
 lines=[f"AUTHORIZE CONTRIBUTION RECORD — {data['work']['title']}",'']
 for person,events in by.items():
  lines.append(person)
  for e in events:lines.append(f"- {e['contribution_type']}: {e['note']} [{e['verification_state']}]")
  lines.append('')
PLACEHOLDER
@app.get('/api/works/<wid>')
def api_work(wid):
 data=store.get_work(wid); return (jsonify(data),200) if data else (jsonify(error='not found'),404)
@app.get('/health')
def health(): return jsonify(status='ok',product='AuthorIZE',expansion='Author Identity · Zero-loss · Database',version='1.0.0')
if __name__=='__main__':app.run(host='0.0.0.0',port=int(os.environ.get('PORT','8015')),debug=False)
