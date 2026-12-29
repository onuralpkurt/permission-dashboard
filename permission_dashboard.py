#!/usr/bin/env python3
"""Offline comparison of user-exported application permission snapshots."""
import argparse, json, sys
from pathlib import Path
SENSITIVE={'camera','microphone','location','contacts','accessibility','files'}
ALIASES={x:x for x in SENSITIVE}; ALIASES.update({'storage':'files','file_access':'files'})
def load(path):
 data=json.loads(Path(path).read_text(encoding='utf-8'))
 if not isinstance(data,dict) or data.get('format')!=1 or not isinstance(data.get('captured_at'),str) or not isinstance(data.get('apps'),list): raise ValueError(f'Invalid snapshot format: {Path(path).name}')
 apps={}
 for app in data['apps']:
  if not isinstance(app,dict) or not isinstance(app.get('id'),str) or not isinstance(app.get('permissions'),list): raise ValueError('Each app must have string id and permissions list')
  if app['id'] in apps: raise ValueError('Duplicate app id')
  apps[app['id']]={ALIASES[p.lower()] for p in app['permissions'] if isinstance(p,str) and p.lower() in ALIASES}
 return {'captured_at':data['captured_at'],'apps':apps}
def analyze(paths):
 snaps=sorted((load(p) for p in paths),key=lambda x:x['captured_at']); rows=[]; previous={}
 for snap in snaps:
  grants=[]
  for app,perms in sorted(snap['apps'].items()):
   for permission in sorted((perms-previous.get(app,set())) & SENSITIVE): grants.append({'app':app,'permission':permission})
  rows.append({'captured_at':snap['captured_at'],'new_grants':grants}); previous=snap['apps']
 return rows
def main(argv=None):
 ap=argparse.ArgumentParser(description='Compare user-exported app permission snapshots offline.')
 ap.add_argument('snapshots',nargs='+',help='JSON snapshots; comparison is ordered by captured_at'); args=ap.parse_args(argv)
 try:
  rows=analyze(args.snapshots); print('Permission change timeline (sensitive grants only)')
  for row in rows:
   print(f"\n{row['captured_at']}")
   if not row['new_grants']: print('  No newly granted tracked sensitive permissions.')
   for grant in row['new_grants']: print(f"  NEW GRANT: {grant['app']} — {grant['permission']}")
  print('\nThis report describes snapshot differences only; it is not a malware or safety assessment.')
  return 0
 except (OSError,ValueError,json.JSONDecodeError) as e: print(f'Error: {e}',file=sys.stderr); return 2
if __name__=='__main__': raise SystemExit(main())
