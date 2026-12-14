robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}
all_codes = robotics | electronics
print(all_codes)
shared = robotics & electronics
print(shared)
only_robotics = robotics - electronics
only_electronics = electronics - robotics
print(only_robotics)
print(only_electronics)
sym_diff = robotics ^ electronics
print(sym_diff)
print(sym_diff == (only_robotics | only_electronics))
