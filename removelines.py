#program to remove lines with prefix
file1 = open("Codingal.txt", "r")
file2 = open("CodingalUpdated.txt", "w")

#reading each line from the original
#text file
for line in file1.readlines():
    #reading all lines from file1
    #begin with coding
    if not (line.startswith('Coding')):
        #printign those lines
        print(line)

        #storing only lines that start that
        #do not begin with coding
        file2.write(line)

#close and save the files
file1.close()
file2.close()