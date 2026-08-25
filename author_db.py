import hashlib,sqlite3,uuid
from pathlib import Path
SCHEMA="""
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS works(id TEXT PRIMARY KEY,title TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'draft',created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS revisions(id INTEGER PRIMARY KEY AUTOINCREMENT,work_id TEXT NOT NULL,version INTEGER NOT NULL,content TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE,UNIQUE(work_id,version));
CREATE TABLE IF NOT EXISTS contributions(id TEXT PRIMARY KEY,work_id TEXT NOT NULL,revision_id INTEGER,contributor_id TEXT NOT NULL,actor_type TEXT NOT NULL,contribution_type TEXT NOT NULL,note TEXT NOT NULL DEFAULT '',verification_state TEXT NOT NULL DEFAULT 'system_recorded',created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE,FOREIGN KEY(revision_id) REFERENCES revisions(id) ON DELETE SET NULL);
CREATE TABLE IF NOT EXISTS prompts(id TEXT PRIMARY KEY,contribution_id TEXT NOT NULL,storage_mode TEXT NOT NULL,plaintext TEXT,digest TEXT NOT NULL,FOREIGN KEY(contribution_id) REFERENCES contributions(id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS approvals(id TEXT PRIMARY KEY,work_id TEXT NOT NULL,revision_id INTEGER NOT NULL,gate TEXT NOT NULL,approver_id TEXT NOT NULL,decision TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE,FOREIGN KEY(revision_id) REFERENCES revisions(id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS editions(id TEXT PRIMARY KEY,work_id TEXT NOT NULL,format TEXT NOT NULL,identifier TEXT,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(work_id) REFERENCES works(id) ON DELETE CASCADE);
"""
class Store:
 def __init__(self,path): self.path=str(Path(path)); self.init()
 def con(self):
  c=sqlite3.connect(self.path); c.row_factory=sqlite3.Row; c.execute('PRAGMA foreign_keys=ON'); return c
 def init(self):
  with self.con() as c:c.executescript(SCHEMA)
 def create_work(self,title):
  wid='work_'+uuid.uuid4().hex[:12]
  with self.con() as c:c.execute('INSERT INTO works(id,title) VALUES (?,?)',(wid,title))
  return wid
 def works(self):
  with self.con() as c:return [dict(r) for r in c.execute('SELECT * FROM works ORDER BY created_at DESC')]
 def get_work(self,wid):
  with self.con() as c:
   w=c.execute('SELECT * FROM works WHERE id=?',(wid,)).fetchone()
   if not w:return None
   return {'work':dict(w),'revisions':[dict(r) for r in c.execute('SELECT * FROM revisions WHERE work_id=? ORDER BY version DESC',(wid,))],'contributions':[dict(r) for r in c.execute('SELECT * FROM contributions WHERE work_id=? ORDER BY created_at,id',(wid,))],'approvals':[dict(r) for r in c.execute('SELECT * FROM approvals WHERE work_id=? ORDER BY created_at',(wid,))],'editions':[dict(r) for r in c.execute('SELECT * FROM editions WHERE work_id=? ORDER BY created_at',(wid,))]}
 def save_revision(self,wid,content):
  d=hashlib.sha256(content.encode()).hexdigest()
  with self.con() as c:
   v=c.execute('SELECT COALESCE(MAX(version),0)+1 v FROM revisions WHERE work_id=?',(wid,)).fetchone()['v']; cur=c.execute('INSERT INTO revisions(work_id,version,content,digest) VALUES (?,?,?,?)',(wid,v,content,d)); return cur.lastrowid,v
 def add_ac(self,wid,revision_id,contributor,ctype,note,actor='human'):
  cid='ac_'+uuid.uuid4().hex[:12]
  with self.con() as c:c.execute('INSERT INTO contributions(id,work_id,revision_id,contributor_id,actor_type,contribution_type,note) VALUES (?,?,?,?,?,?,?)',(cid,wid,revision_id,contributor,actor,ctype,note))
  return cid
 def add_prompt(self,cid,text,mode='full'):
  pid='prompt_'+uuid.uuid4().hex[:12]; d=hashlib.sha256(text.encode()).hexdigest(); plaintext=text if mode in {'full','redacted'} else None
  with self.con() as c:c.execute('INSERT INTO prompts(id,contribution_id,storage_mode,plaintext,digest) VALUES (?,?,?,?,?)',(pid,cid,mode,plaintext,d))
  return pid
 def approve(self,wid,revision_id,approver='publisher'):
  aid='approval_'+uuid.uuid4().hex[:12]
  with self.con() as c:c.execute("INSERT INTO approvals(id,work_id,revision_id,gate,approver_id,decision) VALUES (?,?,?,?,?,'approved')",(aid,wid,revision_id,'editorial',approver))
  return aid
 def add_edition(self,wid,fmt,identifier=None):
  eid='edition_'+uuid.uuid4().hex[:12]
  with self.con() as c:c.execute('INSERT INTO editions(id,work_id,format,identifier) VALUES (?,?,?,?)',(eid,wid,fmt,identifier))
  return eid
