#!/usr/bin/env python3
"""htmltable - Generate HTML tables from CSV. Zero deps."""
import sys,csv
def main():
    src=open(sys.argv[1]) if len(sys.argv)>1 else sys.stdin
    rows=list(csv.reader(src))
    if not rows:return
    print('<table>')
    print('<thead><tr>'+''.join(f'<th>{h}</th>' for h in rows[0])+'</tr></thead>')
    print('<tbody>')
    for r in rows[1:]:print('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>')
    print('</tbody></table>')
if __name__=='__main__':main()
