par = "Lorem ipsum dolor sit amet consectetur adipiscing elit Curabitur eget bibendum turpis Curabitur scelerisque eros ultricies venenatis mi at tempor nisl Integer tincidunt accumsan cursus"

counts = {}

# Your code here
for i in par:
    if i == " ":
        continue
    counts.setdefault(i.lower(), 0)
    counts[i.lower()]+=1


print(counts)
