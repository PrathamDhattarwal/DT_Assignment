import json
import os

# -------- Load Tree --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
tree_path = os.path.join(BASE_DIR, "..", "tree", "reflection-tree.json")

with open(tree_path, "r", encoding="utf-8") as f:
    tree = json.load(f)

nodes = {node["id"]: node for node in tree}

# -------- State --------
state = {
    "axis1": {"internal": 0, "external": 0},
    "axis2": {"contribution": 0, "entitlement": 0},
    "axis3": {"self": 0, "others": 0},
    "answers": {}
}

# -------- Helpers --------

def divider():
    print("\n" + "-" * 50)

def get_children(parent_id):
    return [n for n in tree if n.get("parentId") == parent_id]

def apply_signals(signals):
    for signal in signals:
        axis, side = signal.split(":")
        state[axis][side] += 1

def get_dominant(axis):
    a = state[axis]
    return max(a, key=a.get)

def interpolate(text):
    for node_id, answer in state["answers"].items():
        text = text.replace(f"{{{node_id}.answer}}", answer)

    text = text.replace("{axis1.dominant}", get_dominant("axis1"))
    text = text.replace("{axis2.dominant}", get_dominant("axis2"))
    text = text.replace("{axis3.dominant}", get_dominant("axis3"))

    return text

def evaluate_condition(condition):
    lhs, op, rhs = condition.split()
    axis_l, side_l = lhs.split(".")
    axis_r, side_r = rhs.split(".")

    val_l = state[axis_l][side_l]
    val_r = state[axis_r][side_r]

    return val_l > val_r if op == ">" else val_l >= val_r

# -------- Engine --------

current_id = "START"

while True:
    node = nodes[current_id]
    node_type = node["type"]

    if node_type in ["start", "reflection", "bridge", "summary", "end", "section"]:
        divider()
        print(interpolate(node["text"]))

    if node_type == "question":
        divider()
        print(node["text"])
        options = node["options"]

        for i, opt in enumerate(options):
            print(f"{i+1}. {opt['text']}")

        while True:
            try:
                choice = int(input("Select option: ")) - 1
                if 0 <= choice < len(options):
                    break
            except:
                pass
            print("Invalid input. Try again.")

        selected = options[choice]
        state["answers"][node["id"]] = selected["text"]

        if "signals" in selected:
            apply_signals(selected["signals"])

        print(f"\n→ You selected: {selected['text']}")

    elif node_type == "decision":
        for cond in node["conditions"]:
            if evaluate_condition(cond["if"]):
                current_id = cond["goto"]
                break
        continue

    if node_type == "bridge":
        current_id = node["target"]
        continue

    if node_type == "end":
        break

    children = get_children(node["id"])
    if children:
        current_id = children[0]["id"]
    else:
        break