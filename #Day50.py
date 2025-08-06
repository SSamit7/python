f = open("filereading.txt", "r")
lines = f.readlines()
f.close()

i = 0
for line in lines:
    i += 1
    line = line.strip()
    parts = line.split(" ")

    m1 = parts[0]  # Physics
    m2 = parts[1]  # DL
    m3 = parts[2]  # Math
    m4 = parts[3]  # IIT
    m5 = parts[4]  # C

    print(f"roll no {i} marks:")
    print(f"  Physics: {m1}")
    print(f"  DL     : {m2}")
    print(f"  Math   : {m3}")
    print(f"  IIT    : {m4}")
    print(f"  C      : {m5}")
    


