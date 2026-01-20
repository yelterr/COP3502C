theInput = input()
aList = theInput.split()

areaCode = int(aList[0])
prefix = int(aList[1])
line = int(aList[2])

us = f"+1 ({areaCode}){prefix}-{line}"
br = f"+55 ({areaCode}){prefix+100}-{line}"
croat = f"+385 ({areaCode}){prefix}-{line+50}"
egypt = f"+20 ({areaCode+30}){prefix}-{line}"
fr = f"+33 ({prefix}){areaCode}-{line}"

print("Country  Phone Number")
print("-------  ------------")
print(f"U.S.     {us}")
print(f"Brazil   {br}")
print(f"Croatia  {croat}")
print(f"Egypt    {egypt}")
print(f"France   {fr}")