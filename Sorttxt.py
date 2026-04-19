def command():
    data = []
    
    route = input(".txt path: ")

    match route:
        case "exit":
            exit()
    
    with open(route, "r", encoding="utf-8") as file:
        for line in file:
            data.append(line.strip("\n"))
    
    data.sort(key=str)

    newname = input("Enter a name for the new file: ")

    with open(newname + ".txt", "w", encoding="utf-8") as newfile:
        for newline in data:
            newfile.write(newline + "\n")

if __name__ == "__main__":
    command()