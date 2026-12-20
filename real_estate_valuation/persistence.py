"""JSON and SQLite persistence."""
import json, sqlite3, pathlib
from .models import Property
from .exceptions import NotFoundError

class JsonStore:
    def __init__(self, path): self.path=pathlib.Path(path)
    def save_all(self, properties):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps([p.to_dict() for p in properties],indent=2),encoding="utf-8")
    def load_all(self):
        if not self.path.exists(): return []
        return [Property.from_dict(d) for d in json.loads(self.path.read_text(encoding="utf-8"))]
    def add(self, prop):
        items=self.load_all(); items=[p for p in items if p.id!=prop.id]+[prop]
        self.save_all(items); return prop
    def get(self, pid):
        for p in self.load_all():
            if p.id==pid: return p
        raise NotFoundError(pid)
    def delete(self, pid):
        items=self.load_all(); kept=[p for p in items if p.id!=pid]
        if len(kept)==len(items): raise NotFoundError(pid)
        self.save_all(kept); return True

class SqliteStore:
    def __init__(self, path=":memory:"):
        self.conn=sqlite3.connect(path)
        self.conn.execute("CREATE TABLE IF NOT EXISTS properties (id TEXT PRIMARY KEY, city TEXT, data TEXT)")
        self.conn.commit()
    def add(self, prop):
        self.conn.execute("INSERT OR REPLACE INTO properties VALUES (?,?,?)",
                          (prop.id, prop.city, json.dumps(prop.to_dict()))); self.conn.commit(); return prop
    def get(self, pid):
        row=self.conn.execute("SELECT data FROM properties WHERE id=?",(pid,)).fetchone()
        if not row: raise NotFoundError(pid)
        return Property.from_dict(json.loads(row[0]))
    def list_by_city(self, city):
        rows=self.conn.execute("SELECT data FROM properties WHERE city=?",(city,)).fetchall()
        return [Property.from_dict(json.loads(r[0])) for r in rows]
    def count(self): return self.conn.execute("SELECT COUNT(*) FROM properties").fetchone()[0]
    def delete(self, pid):
        cur=self.conn.execute("DELETE FROM properties WHERE id=?",(pid,)); self.conn.commit()
        if cur.rowcount==0: raise NotFoundError(pid)
        return True
    def close(self): self.conn.close()
