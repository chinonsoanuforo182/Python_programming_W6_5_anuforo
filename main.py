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


def analyseNumbers(values):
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

    return f"{count};{total};{greatest};{average:.2f}"


def displayResults(filename, results):
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print("Count;Sum;Greatest;Average")
    print(results)
    print()
    print("#### Number analysis - END ####")


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    values = readValues(filename)
    results = analyseNumbers(values)

    displayResults(filename, results)

    print("Program ending.")


main()