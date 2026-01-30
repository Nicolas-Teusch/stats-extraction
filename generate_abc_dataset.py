import json, os, random, string

output_path = "./dataset_50mb.json"

def record():
    return {
        "a": random.randint(0, 255),
        "b": random.randint(0, 2**64 - 1),
        "c": random.randint(0, 65535),
        "d": random.randint(0, 2**32 - 1),
        "e": bool(random.getrandbits(1)),
        "f": random.random() * 1e6,
        "g": random.randint(0, 255),
        "h": random.randint(0, 2**32 - 1),
        "i": random.randint(0, 65535),
        "j": random.randint(0, 2**64 - 1),
    }

target_size = 50 * 1024 * 1024  # 50 MB

count = 0
size = 0

with open(output_path, "w") as f:
    f.write("[\n")
    first = True
    while size < target_size:
        rec = record()
        s = json.dumps(rec)
        if not first:
            f.write(",\n")
            size += 2
        f.write(s)
        size += len(s)
        first = False
        count += 1
    f.write("\n]")

final_size = os.path.getsize(output_path)

print(output_path, final_size, count)
