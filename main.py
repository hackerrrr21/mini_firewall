# -*- coding: utf-8 -*-
import csv

def sort_packs(packs):
    n = len(packs)
    for i in range(n):
        for j in range(0, n-i-1):
            if (packs[j][1] > packs[j+1][1]) or \
               (packs[j][1] == packs[j+1][1] and packs[j][0] > packs[j+1][0]):
                # Swap
                packs[j], packs[j+1] = packs[j+1], packs[j]
    return packs

def packet_priority(file):
  packets = []
  with open(file, "r") as f:
    data = csv.reader(f)

    for i in data:
      if len(i) < 2 or i[0].strip()=="" or i[1].strip() == "":
        print(f"Skipping packet (missing integer) --> {i}")
        continue

      if i[0].startswith("#") or i[1].startswith("#"):
        print(f"Skipping packet (comments) --> {i}")
        continue

      try:
        serial, priority = int(i[0]), int(i[1])
        packets.append((serial, priority))
      except ValueError:
        print(f"Skipping packet (non-integer) --> {i}")
        continue


    if len(packets) > 10:
      for start in range(0, len(packets), 10):
        batch = packets[start:start+10]
        sorted_packets = sort_packs(batch)
        for serial, priority in sorted_packets:
          print(f"{serial},{priority}")
    else:
      sorted = sort_packs(packets)
      for serial, priority in sorted:
          print(f"{serial},{priority}")

packet_priority("/file.csv")
