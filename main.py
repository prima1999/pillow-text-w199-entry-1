from os import makedirs as ensure_folder
first = "Please stop rehearsing breakups into my stuffing."
second = "I have heard three versions tonight,"
third = "and I am rooting for her now."
message = first + " " + second + " " + third
ensure_folder("/output", exist_ok=True)
target = open("/output/entry.txt", "w", encoding="utf-8")
target.write(message)
target.close()
