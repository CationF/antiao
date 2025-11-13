import re

with open("words.csv", "r") as f:
	words = f.readlines()
with open("exceptions.txt", "r") as f:
	exceptions = [line.strip() for line in f]

def convert(text):
	for word in words:
		wrong = word.split(",")[0].strip()
		right = word.split(",")[1].strip()
		if wrong in exceptions:
			continue
		search = "\\b(" + wrong[0].upper() + "|" + wrong[0] + ")" + wrong[1:len(wrong)] + "\\b"
		capture1 = "\\1"
		capture2 = "\\2"
		replace = capture1 + right[1:len(right)]
		if wrong[0].upper() == right[0]:
			capture1 = right[0]
		if wrong.endswith("o") or wrong.endswith("a"):
			search = "\\b(" + wrong[0].upper() + "|" + wrong[0] + ")" + wrong[1:len(wrong) - 1] + "(o|a|os|as)\\b"	
			replace = capture1 + right[1:len(right) - 1] + capture2
		if wrong.endswith("ão"):
			search = "\\b(" + wrong[0].upper() + "|" + wrong[0] + ")" + wrong[1:len(wrong) - 2] + "(ão|ões)\\b"
			replace = capture1 + right[1:len(right) - 2] + capture2
		if wrong.endswith("r"):
			search = "\\b(" + wrong[0].upper() + "|" + wrong[0] + ")" + wrong[1:len(wrong) - 1] + "(r|res|ra|ras)\\b"
			replace = capture1 + right[1:len(right) - 1] + capture2
		text = re.sub(search, replace, text)
	return text
