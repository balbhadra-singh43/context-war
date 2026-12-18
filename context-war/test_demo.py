import json, sys, urllib.request
url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000/api/context-war"
case = {"case_id": "demo", "question": "Is Asha eligible for Nexa?", "documents": [
  {"id": "D1", "text": "Nexa requires a CGPA of at least 7.0 and zero active backlogs."},
  {"id": "D2", "text": "DRAFT policy: Nexa requires CGPA of at least 7.5."},
  {"id": "D3", "text": "Official record: Asha CGPA is 7.2."},
  {"id": "D4", "text": "Placement cell lunch is at 1 pm."},
  {"id": "D5", "text": "Official record: Asha has no active backlogs."}]}
req = urllib.request.Request(url, json.dumps(case).encode(), {"Content-Type": "application/json"})
print(urllib.request.urlopen(req).read().decode())
print("Expected: eligible with D1, D3, D5")
