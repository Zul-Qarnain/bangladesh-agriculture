#!/usr/bin/env python3
"""
Parser for BBS "45 Years Agriculture Statistics of Major Crops" (1970-71..2014-15).
Extracts district-level and division-level rows into long-format CSV.

Handles:
- Multi-year tables (columns repeat per year)
- Wrapped region names (continuation lines)
- Division subtotal rows (named "...Division" or "...Region"), national total row
- Varying column schemas: Local/HYV/Total, Broadcast/Transplant/HYV, Hybrid, Yield-per-acre (wheat)
"""
import re, csv, json
from collections import OrderedDict

SRC = "/home/admin/.hermes/cache/scratch/sdg_doc.txt"
OUTD = "/home/admin/agri-dataset/source_csv"
import os
os.makedirs(OUTD, exist_ok=True)

def norm(s):
    s = re.sub(r'\s+',' ', s).strip()
    for a,b in [("Cox’s","Cox's"),("Mymenshing","Mymensingh"),("Mymensingh","Mymensingh"),
                ("Jashore","Jessore"),("Cumilla","Comilla"),("Barishal","Barisal"),
                ("Bakergonj","Barguna"),("Bakerganj","Barguna"),("Kustia","Kushtia"),
                ("Noagaon","Naogaon"),("Nawabgonj","Nawabganj"),("Nawabganj","Nawabganj"),
                ("Maulavibazar","Maulavibazar"),("Sunamgonj","Sunamgonj"),("Hobigonj","Hobigonj"),
                ("Munsigonj","Munsigonj"),("Manikgonj","Manikgonj"),("Gopalgonj","Gopalgonj"),
                ("Kishoregonj","Kishoregonj"),("Sirajgonj","Sirajgonj"),("Chittagong","Chittagong"),
                ("Bandarban","Bandarban"),("Khagrachari","Khagrachari"),("Rangamati","Rangamati"),
                ("Brahmanbaria","Brahmanbaria"),("Lakshmipur","Lakshmipur"),("Gaibanda","Gaibandha"),
                ("Thakurgaon","Thakurgaon"),("Panchagar","Panchagar"),("Lalmonirhat","Lalmonirhat"),
                ("Nilphamari","Nilphamari"),("Joypurhat","Joypurhat"),("Jhalakathi","Jhalokati"),
                ("Perojpur","Pirojpur"),("Patuakhali","Patuakhali"),("Bhola","Bhola"),
                ("Chuadanga","Chuadanga"),("Meherpur","Meherpur"),("Jhenaidah","Jhenaidah"),
                ("Magura","Magura"),("Narail","Narail"),("Satkhira","Satkhira"),
                ("Bagerhat","Bagerhat"),("Faridpur","Faridpur"),("Gopalganj","Gopalgonj"),
                ("Madaripur","Madaripur"),("Munshiganj","Munsigonj"),("Narayanganj","Narayangonj"),
                ("Narsingdi","Narsingdi"),("Rajbari","Rajbari"),("Shariatpur","Shariatpur"),
                ("Tangail","Tangail"),("Jamalpur","Jamalpur"),("Sherpur","Sherpur"),
                ("Netrokona","Netrokona"),("Kishoreganj","Kishoregonj"),("Mymensingh","Mymensingh"),
                ("Habiganj","Hobigonj"),("Moulvibazar","Maulavibazar"),("Sunamganj","Sunamgonj"),
                ("Naogaon","Naogaon"),("Natore","Natore"),("Chapainawabganj","Nawabganj"),
                ("Pabna","Pabna"),("Rajshahi","Rajshahi"),("Sirajganj","Sirajgonj"),
                ("Dinajpur","Dinajpur"),("Kurigram","Kurigram"),("Rangpur","Rangpur"),
                ("Naogon","Naogaon")]:
        s = s.replace(a,b)
    return s

def crop_of(tid):
    p=tid.split('.')
    if p[0]=='1': return {'1':'Aus','2':'Aman','3':'Boro'}.get(p[1],'Rice')
    if p[0]=='2': return 'Jute'
    if p[0]=='3': return 'Potato'
    if p[0]=='4': return 'Wheat'
    return 'Unknown'

def year_re():
    return re.compile(r'((?:19|20)\d{2})\s*[-–]\s*(\d{2,4})')

def parse_years(header_text):
    yrs=[]
    for m in year_re().finditer(header_text):
        a=int(m.group(1)); b=int(m.group(2))
        if b<100: b=(a//100)*100+b
        if b<a: b=a+1
        yrs.append((a,b))
    out=[]
    seen=set()
    for y in yrs:
        if y not in seen: seen.add(y); out.append(y)
    return out

NUM_RE = re.compile(r'-?\d+(?:\.\d+)?')

def split_row(line):
    """Split a data line into (serial, name, [numeric values])."""
    m = re.match(r'^(\d{1,2})\s+(.*)$', line)
    if not m: return None
    serial = m.group(1)
    rest = m.group(2)
    toks = rest.split()
    # name = leading non-numeric tokens
    name_parts=[]; i=0
    while i < len(toks) and not NUM_RE.fullmatch(toks[i]):
        name_parts.append(toks[i]); i+=1
    name = ' '.join(name_parts)
    nums = [float(t) for t in toks[i:] if NUM_RE.fullmatch(t)]
    return serial, name, nums

def load_blocks():
    text=open(SRC,encoding='utf-8').read()
    lines=text.split('\n')
    blocks=[]; cur=None
    for ln in lines:
        m=re.match(r'^\s*Table:([0-9.]+)\s*$', ln)
        if m:
            tid=m.group(1)
            if cur is not None:
                if cur['id']==tid:
                    cur['lines'].append(ln); continue
                blocks.append(cur)
            cur={'id':tid,'lines':[]}
            continue
        if cur is not None:
            cur['lines'].append(ln)
    if cur: blocks.append(cur)
    return blocks

def is_header_line(line):
    """True if line is a header/schema line (contains no leading serial+name pattern that is data)."""
    return not re.match(r'^\s*\d{1,2}\s+[A-Za-z]', line)

def parse_block(b):
    tid=b['id']; crop=crop_of(tid)
    lines=b['lines']
    # Merge continuation lines: a data row may wrap. Join lines that don't start with serial.
    # First isolate header zone: everything before the first data row.
    # Find first line that looks like a data row: ^\s*\d{1,2}\s+<Name> where Name is alphabetic
    data_start=None
    for i,ln in enumerate(lines):
        if re.match(r'^\s*\d{1,2}\s+[A-Za-z]', ln):
            # check the name token isn't "No." "Name" header words
            m=re.match(r'^\s*(\d{1,2})\s+([A-Za-z][A-Za-z .’\'\-]*)', ln)
            if m:
                nm=m.group(2).strip()
                if nm.lower() not in ('no.','no','sl.','sl','name','districts','district','division','region','zila','zilla'):
                    data_start=i; break
    if data_start is None:
        return None
    header_lines = lines[:data_start]
    body = lines[data_start:]
    years = parse_years('\n'.join(header_lines))
    if not years:
        years=[(None,None)]
    # Join wrapped rows: iterate body; if a line starts with serial, it's a new row; else append to previous row's name
    joined=[]
    for ln in body:
        s=ln.rstrip('\n').strip()
        if not s: continue
        if re.match(r'^\s*\d{1,2}\s+[A-Za-z]', s):
            joined.append(s)
        else:
            if joined:
                joined[-1] = joined[-1] + ' ' + s
    rows=[]
    for s in joined:
        r=split_row(s)
        if r: rows.append(r)
    return {'id':tid,'crop':crop,'years':years,'header':header_lines,'rows':rows}

# column schema detection from header tokens
SCHEMA_TOKENS = ['local','hyv','hybrid','broadcast','transplant','total','area','production','yield','maund','hectare','hectares','acre','acres','loca','hyv']

def detect_schema(header_lines, ncols):
    """Return list of (variety, metric) length ncols, or None if unknown."""
    ht = ' '.join(header_lines).lower()
    # count occurrences of variety keywords
    nlocal = len(re.findall(r'\blocal\b', ht))
    nhyv = len(re.findall(r'\bhyv\b', ht))
    nhybrid = len(re.findall(r'\bhybrid\b', ht))
    nbc = len(re.findall(r'\bbroadcast\b', ht))
    ntsp = len(re.findall(r'\btransplant\b', ht))
    ntotal = len(re.findall(r'\btotal\b', ht))
    narea = len(re.findall(r'\barea\b', ht))
    nprod = len(re.findall(r'\bproduction\b|productio', ht))
    nyield = len(re.findall(r'\byield\b', ht))
    nmaund = len(re.findall(r'\bmaund\b', ht))
    nhec = len(re.findall(r'\bhectare', ht))
    nac = len(re.findall(r'\bacres\b', ht))
    return dict(local=nlocal,hyv=nhyv,hybrid=nhybrid,broadcast=nbc,transplant=ntsp,total=ntotal,
                area=narea,production=nprod,yield=nyield,maund=nmaund,hectare=nhec,acres=nac)

def main():
    blocks=load_blocks()
    print(f"Blocks: {len(blocks)}")
    out_rows=[]  # long-format records
    problems=[]
    for b in blocks:
        p=parse_block(b)
        if p is None:
            problems.append((b['id'],'no data rows')); continue
        tid=p['id']; crop=p['crop']; years=p['years']; rows=p['rows']
        # determine column count pattern from first data row
        ncols=len(rows[0][2]) if rows else 0
        # header schema
        sch=detect_schema(p['header'], ncols)
        # Number of years known; effective column groups:
        # Distinguish two layouts:
        # A) multi-year stacked: columns = years * groups, each group = varieties*metrics
        # B) single-year: columns = groups
        # We can guess groups per year from ncols vs years count.
        n_years=len(years)
        # We'll store raw; schema interpretation done in a second pass (schema_pass.py) per crop.
        # Here: write raw rows to a per-table JSON for inspection.
        out_rows.append({'id':tid,'crop':crop,'years':[list(y) for y in years],'ncols':ncols,
                         'schema':sch,'rows':[[r[0],r[1],r[2]] for r in rows]})
    with open(os.path.join(OUTD,'raw_tables.json'),'w') as f:
        json.dump(out_rows,f,indent=1)
    print(f"Parsed {len(out_rows)} tables, {len(problems)} problems")
    for p in problems[:20]: print('PROBLEM',p)

if __name__=='__main__':
    main()
