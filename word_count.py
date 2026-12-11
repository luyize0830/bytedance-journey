import json

text=open("words.txt",encoding="utf-8").read()
print(text)
words=text.split()
print(words)
counts={}
for w in words:
	counts[w] = counts.get(w,0) + 1
print(counts)


top10 = sorted(counts.items(),key=lambda x: x[1],reverse=True)[:10]
print(top10)

with open("result.json","w",encoding="utf-8") as f:
	json.dump(top10,f,ensure_ascii=False,indent=2)