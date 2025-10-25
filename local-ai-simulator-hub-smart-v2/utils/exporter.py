cat > utils/exporter.py <<'EOF'
import os, json, csv, datetime

def export_session(output_dir='data/exports'):
    os.makedirs(output_dir, exist_ok=True)
    log_path = 'data/logs/session.log'
    if not os.path.exists(log_path):
        with open(os.path.join(output_dir,'note.txt'),'w') as f:
            f.write('No session.log found. Run some modes first.')
        return

    entries = []
    with open(log_path,'r') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            try:
                entries.append(json.loads(line))
            except Exception:
                pass

    ts = datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    json_path = os.path.join(output_dir,f'session_{ts}.json')
    with open(json_path,'w') as jf:
        json.dump(entries, jf, indent=2)

    csv_path = os.path.join(output_dir,f'session_{ts}.csv')
    with open(csv_path,'w',newline='') as cf:
        writer = csv.writer(cf)
        writer.writerow(['timestamp','mode','query','result_preview'])
        for e in entries:
            preview = str(e.get('result'))[:200]
            writer.writerow([e.get('timestamp'), e.get('mode'), e.get('query'), preview])

    html_path = os.path.join(output_dir,f'session_{ts}.html')
    with open(html_path,'w') as hf:
        hf.write('<html><body><h1>Session Export</h1>\n')
        for e in entries:
            hf.write(f"<h3>{e.get('timestamp')} - {e.get('mode')}</h3>\n<pre>{json.dumps(e.get('result'),indent=2)}</pre>\n")
        hf.write('</body></html>')

    return {'json':json_path,'csv':csv_path,'html':html_path}
EOF
