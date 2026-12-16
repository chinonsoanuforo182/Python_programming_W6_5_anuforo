SEPARATOR = ";"


def readValues(filename):
    values = ""

    file = open(filename, "r")

    for line in file:
        line = line.strip()

        if values == "":
            values = line
        else:
            values += SEPARATOR + line

    file.close()

    return values


def analyseValues(values):
    numbers = values.split(SEPARATOR)

    count = len(numbers)
    total = 0
    greatest = 0

    for number in numbers:
        value = int(number)

        total += value

        if value > greatest:
            greatest = value

    average = total / count

    return f"Count;Sum;Greatest;Average\n{count};{total};{greatest};{average:.2f}\n"


def displayResults(filename, results):
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print(results, end="")
    print()
    print("#### Number analysis - END ####")


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    values = readValues(filename)
    results = analyseValues(values)

    displayResults(filename, results)

    print("Program ending.")


if __name__ == "__main__":
    main()
