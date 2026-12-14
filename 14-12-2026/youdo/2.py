active_ids = {"V01", "V02", "V04"}
for vid in active_ids:
    print(vid)
active_ids.add("V03")
active_ids.update({"V04", "V05"})
active_ids.remove("V02")
active_ids.discard("V09")
print(len(active_ids))
for vid in active_ids:
    print(vid)
