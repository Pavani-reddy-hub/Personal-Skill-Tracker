import json, os

FILE = "skills.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(data):
    json.dump(data, open(FILE, "w"), indent=2)

def add_skill():
    d = load()
    name = input("Enter skill name: ")
    desc = input("Enter description: ")
    d.append({"name": name, "desc": desc, "sessions": []})
    save(d)
    print("✅ Skill added!")

def update_skill():
    d = load()
    if not d:
        print("No skills to update."); return
    for i, s in enumerate(d): print(i+1, s["name"])
    i = int(input("Select skill to update: ")) - 1
    if 0 <= i < len(d):
        d[i]["name"] = input("New name (leave blank to keep): ") or d[i]["name"]
        d[i]["desc"] = input("New desc (leave blank to keep): ") or d[i]["desc"]
        save(d); print("✅ Updated.")
    else:
        print("Invalid selection.")

def delete_skill():
    d = load()
    if not d:
        print("No skills to delete."); return
    for i, s in enumerate(d): print(i+1, s["name"])
    i = int(input("Delete which skill: ")) - 1
    if 0 <= i < len(d):
        d.pop(i); save(d); print("🗑 Deleted.")
    else:
        print("Invalid selection.")

def log_session():
    d = load()
    if not d:
        print("No skills found. Add a skill first."); return
    for i, s in enumerate(d): print(i+1, s["name"])
    i = int(input("Select skill: ")) - 1
    if 0 <= i < len(d):
        mins = input("Minutes practiced: ")
        note = input("Note: ")
        d[i]["sessions"].append({"mins": mins, "note": note})
        save(d)
        print("🕒 Logged!")
    else:
        print("Invalid selection.")

def report():
    d = load()
    if not d:
        print("No data yet."); return
    for s in d:
        total = sum(int(x["mins"]) for x in s["sessions"]) if s["sessions"] else 0
        print(f"\n📘 {s['name']} – {s['desc']}")
        print(f"  Sessions: {len(s['sessions'])}, Total mins: {total}")
        for x in s["sessions"]:
            print(f"   • {x['mins']} min – {x['note']}")

def main():
    while True:
        print("\n1.Add  2.Update  3.Delete  4.Log  5.Report  0.Exit")
        c = input("Choose: ").strip()
        if c == "1": add_skill()
        elif c == "2": update_skill()
        elif c == "3": delete_skill()
        elif c == "4": log_session()
        elif c == "5": report()
        elif c == "0":
            print("Goodbye! 👋"); break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
