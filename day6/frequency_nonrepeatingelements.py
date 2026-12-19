text=input("Enter the string: ")
freq ={}
for ch in text:
    freq[ch]=freq.get(ch,0)+1
print("Character frequency:")
for ch, count in freq.items():
    if freq[ch]>1:
        print("Repeating element:",ch,"count:",count)
    else:
        print("Non-dup element:",ch,"count:",count)