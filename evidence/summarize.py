import json, sys
for path in sys.argv[1:]:
    print("=====", path)
    for line in open(path, encoding="utf-8"):
        e = json.loads(line)
        if e.get("type") == "system" and e.get("subtype") == "init":
            print("skills:", e.get("skills"))
        elif e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c["type"] == "tool_use":
                    print("TOOL", c["name"], json.dumps(c["input"], ensure_ascii=False)[:160])
        elif e.get("type") == "result":
            print("RESULT:", e.get("result", e.get("subtype"))[:1500])
            print("denials:", e.get("permission_denials"))
