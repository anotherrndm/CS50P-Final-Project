import argparse
import csv


def main():
    parser = argparse.ArgumentParser(description="Translate into and out of pig latin!")
    parser.add_argument("-f", "--file", help="(OPTIONAL) File name to be translated.", type=str)
    parser.add_argument("-m", "--mode", help="Choose whether to translate 'into' or 'out' of pig latin.", type=str)
    args = parser.parse_args()

    # Determine mode of translation
    if args.file:
        rewrite_file(args.file)
    elif args.mode:
        if args.mode.lower() == "into":
            print(translate_to(input("Enter text: ")))
        elif args.mode.lower() == "out":
            print(translate_from(input("Enter text: ")))
        else:
            print("Invalid mode!")
    else:
        print("usage: Use [-f FILE] to translate a file, or [-m MODE] to choose between translating 'into' or 'out of' piglatin.")


def translate_to(s):
    vowels = ("a", "e", "i", "o", "u")
    words = s.split()
    translated = []

    for word in words:
        # Capitalization
        titlecase = word.istitle()
        uppercase = False
        if len(word) > 1:
            uppercase = word.isupper()
        lower = word.lower()

        # Puntcuation
        punctuation = ""
        while lower and lower[-1] in "?!.,":
            punctuation = lower[-1] + punctuation
            lower = lower[:-1]

        # Vowels
        if lower.startswith(vowels):
            result = f"{lower}-yay"
        else:
            consonants = ""
            for letter in lower:
                if letter in vowels:
                    break
                consonants += letter
            result = f"{lower[len(consonants):]}-{consonants}ay"
            if result.startswith("-"): #if no vowels in word
                result = f"{consonants}-ay"

        result = result + punctuation

        # Uppercase
        if uppercase:
            result = result.upper()
        elif titlecase:
            result = result[0].upper() + result[1:]

        translated.append(result)

    return " ".join(translated)


def translate_from(s):
    words = s.split()
    translated = []

    for word in words:
        # Punctuation
        is_punc = False
        if word.endswith("?") or word.endswith("!") or word.endswith(",") or word.endswith("."):
            punctuation = word[-1]
            word = word[:-1]
            is_punc = True

        word = word[:-2]

        pre, post = word.lower().split("-")

        # Capitalization
        titlecase = (word[:-1]).istitle()
        uppercase = False
        if len(pre) > 1:
            uppercase = (word[:-1]).isupper()
        lower = word.lower()

        # Move consonants to front
        if post == "y":
            result = pre
        else:
            result = f"{post}{pre}"

        if uppercase:
            result = result.upper()
        elif titlecase:
            result = result[0].upper() + result[1:]

        if is_punc:
            result = result + punctuation

        translated.append(result)

    return " ".join(translated)


def rewrite_file(file):
    try:
        # Determine extension and compatability
        supported_extensions = ["csv", "txt", "text", "tsv"]
        name, extension = file.rsplit(".", 1)
        if extension not in supported_extensions:
            print("The translator does not support that type of file!")
            return

        translated = []
        new_file = f"{translate_to(name)}.{extension}"

        if extension == "txt" or extension == "text":
            with open(file) as f:
                lines = f.readlines()
                for line in lines:
                    translated.append(translate_to(line))

            with open(new_file, "w") as f:
                for line in translated:
                    line = f"{line}\n"
                    f.writelines(line)

        # Translate csv or tsv file
        elif extension == "csv" or extension == "tsv":

            if extension == "tsv":
                delimiter = "\t"
            else:
                delimiter = ","

            filerows = []
            with open(file) as f:
                reader = csv.DictReader(f, delimiter=delimiter)
                fieldnames = [translate_to(column) for column in reader.fieldnames]
                for row in reader:
                    filerows.append(row)

            with open(new_file, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=delimiter)
                writer.writeheader()
                for row in filerows:
                    new_row = {}
                    for key, value in row.items():
                        new_row[translate_to(key)] = translate_to(value)
                    writer.writerow(new_row)

    except FileNotFoundError:
        print(f"Could not read {file}")


if __name__ == "__main__":
    main()
