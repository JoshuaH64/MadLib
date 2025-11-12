class WordBank:
    def __init__(self):
        self.noun = ""
        self.verb = ""
        self.adjective = ""
        self.place = ""
        self.emotion = ""
        self.animal = ""
        self.celebrity = ""
        self.object = ""

def collect_words():
    wb = WordBank()
    wb.noun = input("Enter a noun: ")
    wb.verb = input("Enter a verb: ")
    wb.adjective = input("Enter an adjective: ")
    wb.place = input("Enter a place: ")
    wb.emotion = input("Enter an emotion: ")
    wb.animal = input("Enter an animal: ")
    wb.celebrity = input("Enter a celebrity: ")
    wb.object = input("Enter an object: ")
    return wb

def create_story(wb):
    story = (
        f"One day, a {wb.adjective} {wb.noun} decided to {wb.verb} in {wb.place}. "
        f"Suddenly, a {wb.animal} appeared, making everyone feel {wb.emotion}. "
        f"Just then, {wb.celebrity} arrived holding a {wb.object}, and everything changed!"
    )
    return story

def main():
    wb = collect_words()
    story = create_story(wb)
    print("\nYour Mad Libs Story:")
    print(story)
    with open("madlib_story.txt", "w") as f:
        f.write(story)

if __name__ == "__main__":
    main()
