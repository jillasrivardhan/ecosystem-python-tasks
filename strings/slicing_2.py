
s = "HelloWorld"

print(s[5:])

s = "ComputerScience"

print(s[1:14])

s = "InformationTechnology"

print(s[-10:])

s = "DataAnalysis"

print(s[2:9])

s = "ProgrammingLanguage"

print(s[1::2])

# ------------------------------------------
# ADVANCED SLICING
# ------------------------------------------

s = "abcdefghij"

result = s[4::-1] + s[5:]

print(result)

s = "1234567890"

print(s[1::2])

s = "SlicingIsFun"

result = s[-3:] + s[3:-3] + s[:3]

print(result)