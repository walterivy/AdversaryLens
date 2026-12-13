from pathlib import Path
import json
import hashlib

LESSONS = [
('incident-response','Introduction to IR Investigations','eyAMpCJ7','Build an evidence inventory and record SHA-256 hashes.','Compare hashes before and after copying a synthetic evidence file.'),
('malware-persistence','Investigating Malware Persistence','gm_w8AY8','Recognize unusual startup entries.','Review synthetic startup records for unexpected executable paths.'),
('running-malware','Detecting Running Malware','g4yzQfd2','Understand process trees and execution context.','Review synthetic process records for unusual parent-child relationships.'),
('malware-remnants','Detecting Malware Remnants','g7kiUhjy','Distinguish execution evidence from file presence.','Compare mock Prefetch and file inventory records.'),
('registry-forensics','Windows Registry Forensics','e4J7HR78','Understand registry hives and timestamps.','Review an exported synthetic registry record and document its provenance.'),
('registry-tools','Registry Forensics Tools','em-gCRB9','Compare forensic parser outputs.','Compare two mock exports of the same registry key.'),
('registry-network-evidence','Network Evidence in the Registry','gkM77yvt','Correlate host network artifacts with other evidence.','Compare synthetic network profile records and connection logs.'),
('trojan-defense','Countering the Trojan Defense','e4dBGjeQ','Evaluate competing explanations for observed activity.','Write two hypotheses and identify evidence needed to distinguish them.'),
('sandboxing','Malware Sandboxing','e9pvj3Yj','Interpret behavioral reports without executing samples.','Review a mock sandbox report and separate observations from conclusions.'),
('fuzzy-matching','Fuzzy Malware Matching','eMB-h-k3','Understand exact versus approximate similarity.','Compare hashes of two benign text files differing by one character.'),
('wmi-malware','WMI Malware','gQUr4Mpy','Recognize WMI-related forensic artifacts.','Review synthetic WMI event records and document suspicious context.'),
('mimikatz-detection','Mimikatz Abuse','ejMbZYP7','Recognize potential credential-access evidence.','Review mock process-access alerts without running credential tools.'),
('smbexec-detection','Impacket Smbexec','dJjCC9Wn','Recognize potential remote service execution evidence.','Correlate synthetic service creation and authentication events.'),
('atexec-detection','Impacket Atexec','eW24N8s6','Recognize potential remote scheduled task evidence.','Correlate synthetic task registration and authentication events.')]
root=Path.cwd()
def create(path, content):
    p=root/path
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_text(encoding='utf-8-sig',errors='replace').strip() not in ('', '# '+p.parent.name):
        print('Preserved:',path); return
    p.write_text(content,encoding='utf-8'); print('Created:',path)
for i,(slug,title,url,goal,exercise) in enumerate(LESSONS,1):
    create(f'lessons/{i:02d}-{slug}/README.md',f'# Lesson {i:02d}: {title}\n\n## Reading\n[Original syllabus resource](https://lnkd.in/{url}) (destination not verified).\n\n## Objective\n{goal}\n\n## Exercise plan\n{exercise}\n\n## Assessment\n- What evidence supports your finding?\n- What alternative explanation exists?\n- What additional evidence would increase confidence?\n\n## Status\nStarter lesson outline. Detailed walkthrough and fixtures pending. Use only authorized or synthetic evidence.\n')
create('test_data/lab01/notes.txt','Synthetic training evidence. No real incident data.\n')
create('modules/evidence_inventory.py','''import argparse
import hashlib
import json
from pathlib import Path

def inventory(folder):
    records = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not path.is_symlink():
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(65536), b""):
                    digest.update(chunk)
            records.append({"file": path.relative_to(folder).as_posix(), "sha256": digest.hexdigest(), "bytes": path.stat().st_size})
    return records

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inventory collected evidence")
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Evidence folder does not exist")
    print(json.dumps(inventory(args.folder), indent=2))
''')
p=root/'.gitignore'
existing=p.read_text(encoding='utf-8-sig') if p.exists() else ''
if '.venv/' not in existing.splitlines():
    with p.open('a',encoding='utf-8') as f: f.write('\n.venv/\n')
print('Setup complete. Existing substantive files preserved.')
