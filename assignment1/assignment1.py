# Write your code here.
def hello():
    return "Hello!"

def greet(name):
    return f"Hello, {name}!"

def calc(val1, val2, calculation="multiply"):
    try:
        if (calculation == "divide"):
            return val1 / val2
        elif (calculation == "int_divide"):
            return val1 // val2
    except ZeroDivisionError:
        return "You can't divide by 0!"
    try:
        if (calculation == "subtract"):
            return val1 - val2
    except TypeError:
        return "You can't subtract those values!"
    
    try:
        if (calculation == "modulo"):
            return val1 % val2
    except TypeError:
        return "You can't modulo those values!"
    try:
        if (calculation == "power"):
            return val1 ** val2
    except TypeError:
        return "You can't exponentiate those values!"
    try:
        if (calculation == "multiply"):
            return val1 * val2
    except TypeError:
        return "You can't multiply those values!"
    
    if (calculation == "add"):
        return val1 + val2

def data_type_conversion(value, name):
    try:
        if name == "int":
            return int(value)
        elif name == "str":
            return str(value)
        elif name == "float":
            return float(value)
    except ValueError:
        return f"You can't convert {value} into a {name}."

def grade(*args):
    if not args:
        return "Invalid data was provided."

    try:
        total = sum(args)
        average = total / len(args)
        
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."
    
def repeat(word, count):
    concat = ""
    for i in range(count):
        concat += word
    return concat

def student_scores(metric, **kwargs):
    if not kwargs:
        return "No student data provided."

    try:
        if metric == "mean":
            return sum(kwargs.values()) / len(kwargs)
        elif metric == "best":
            highest_score = -1
            best_student = None
            
            for student, score in kwargs.items():
                if score > highest_score:
                    highest_score = score
                    best_student = student
            return best_student
        else:
            return "Invalid metric. Choose 'mean' or 'best'."
    except TypeError:
        return "Invalid data was provided."
    
def titleize(title):
    new_title = ""
    words = title.split()
    for i, word in enumerate(words):
        if i == 0:
            new_title += word.capitalize()
        elif title[i] in ["a", "on", "an", "the", "of", "and", "is", "in"]:
            new_title += word
        else:
            new_title += word.capitalize()
        
        if not(i == len(words) - 1):
            new_title += " "
    return new_title

def hangman(secret, guess):
    revealed_word = ""
    
    for letter in secret:
        if letter in guess:
            revealed_word += letter
        else:
            revealed_word += "_"
    return revealed_word

def pig_latin(text):
    vowels = "aeiou"
    pig_words = []
    
    words = text.split()
    
    for word in words:
        if word[0] in vowels:
            pig_words.append(word + "ay")
        elif word.startswith("qu"):
            pig_words.append(word[2:] + "quay")
        else:
            consonants = ""
            index = 0
            
            while index < len(word) and word[index] not in vowels:
                consonants += word[index]
                index += 1
                
            if word[index] == "u" and consonants.endswith("q"):
                consonants += "u"
                index += 1
            
            pig_words.append(word[index:] + consonants + "ay")
    
    return " ".join(pig_words)