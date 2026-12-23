#!/usr/bin/env python3
"""Fetch public GitHub contribution calendar using the Actions token."""
import json,os,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; profile=json.loads((ROOT/'data/profile.json').read_text()); token=os.getenv('GITHUB_TOKEN')
if not token: raise SystemExit('GITHUB_TOKEN is required')
query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':profile['login']}}).encode(),headers={'Authorization':'bearer '+token,'User-Agent':'krishanth-profile-renderer'})
try:
 with urllib.request.urlopen(req,timeout=25) as r: payload=json.load(r)
 cal=payload['data']['user']['contributionsCollection']['contributionCalendar']
 days={d['date']:d['contributionCount'] for w in cal['weeks'] for d in w['contributionDays']}
 (ROOT/'data/contributions.json').write_text(json.dumps({'login':profile['login'],'total':cal['totalContributions'],'days':days},indent=2)+'\n')
 print('Fetched',cal['totalContributions'],'contributions')
except Exception as e:
 print('Contribution refresh failed; preserving previous snapshot:',e)
