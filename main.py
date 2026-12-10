"""Check fictional model text for a single strict JSON object, required top-level keys and exact primitive types."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x


def rows(x, limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def ident(s):
    require(isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}',s)), 'invalid identifier')
    return s


def integer(x, low=0, high=10**12):
    require(type(x) is int and low<=x<=high, 'invalid integer')
    return x


def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d, 'duplicate JSON key')
        d[k]=v
    return d


def reject_constant(value):
    raise ValueError('nonfinite JSON constant')


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_pairs, parse_constant=reject_constant)

TYPES={'string':str,'integer':int,'number':(int,float),'boolean':bool,'object':dict,'array':list,'null':type(None)}
def finite_tree(v):
    if type(v) is float: require(math.isfinite(v),'nonfinite number')
    elif isinstance(v,list):
        for a in v: finite_tree(a)
    elif isinstance(v,dict):
        for a in v.values(): finite_tree(a)
def analyze(p):
    fields(p,'output schema'); schema=p['schema']; text=p['output']; require(isinstance(schema,dict) and 1<=len(schema)<=100 and isinstance(text,str) and len(text)<=200000)
    for k,v in schema.items(): ident(k); require(isinstance(v,str) and v in TYPES)
    try:
        obj=parse_json(text); finite_tree(obj)
    except (ValueError,RecursionError): return {'valid':False,'errors':['invalid_strict_json']}
    if not isinstance(obj,dict): return {'valid':False,'errors':['not_object']}
    errors=[]
    for k in sorted(set(schema)-set(obj)): errors.append('missing:'+k)
    if set(obj)-set(schema): errors.append('unexpected_fields')
    for k in sorted(set(obj)&set(schema)):
        allowed=TYPES[schema[k]]; allowed=allowed if isinstance(allowed,tuple) else (allowed,)
        if type(obj[k]) not in allowed: errors.append('type:'+k)
    return {'valid':not errors,'errors':errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(parse_json(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
