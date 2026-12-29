import tempfile, unittest, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import permission_dashboard as p
FIX=Path(__file__).parent/'fixtures'
class DashboardTests(unittest.TestCase):
 def test_fixture_timeline(self):
  rows=p.analyze([FIX/'after.json',FIX/'before.json']); self.assertEqual(rows[0]['captured_at'],'2026-04-01T09:00:00Z'); self.assertEqual(rows[1]['new_grants'],[{'app':'com.example.notes','permission':'camera'},{'app':'com.example.notes','permission':'files'}])
 def test_regrant_after_removal(self):
  with tempfile.TemporaryDirectory() as td:
   paths=[]
   for i,perms in enumerate([['location'],[],['location']]):
    f=Path(td)/f'{i}.json'; f.write_text(json.dumps({'format':1,'captured_at':f'2026-01-0{i+1}T00:00:00Z','apps':[{'id':'app','permissions':perms}]})); paths.append(f)
   self.assertEqual([len(r['new_grants']) for r in p.analyze(paths)],[1,0,1])
 def test_invalid_schema(self):
  with tempfile.TemporaryDirectory() as td:
   f=Path(td)/'bad.json'; f.write_text('{}')
   with self.assertRaises(ValueError): p.load(f)
if __name__=='__main__': unittest.main()
