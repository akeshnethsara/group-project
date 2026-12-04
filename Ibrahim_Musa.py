import random


def main():
    answer = input("Hello Professor. Ibrahim Musa, I am here to help you create exams from a question bank. Do you want me to help you create an exam:(Yes to proceed | No to quit the program)? ").strip().lower()
    if answer == "yes":
        path = input("Please Enter the Path to the Question Bank: ").strip()
        with open(path, "r") as file:
            lines = [line.strip() for line in file if line.strip()]
            questions = [(lines[i], lines[i + 1]) for i in range(0, len(lines), 2)]
        # 2. Ask how many questions to select
        num = int(input(f"How many questions do you want? (1-{len(questions)}): "))
        # 3. Randomly select that exact number of questions
        selected_questions = random.sample(questions, num)
        # 4. Print the selected questions
        print("\n   Selected Questions   ")
        for item in selected_questions:
            print("\n" + item[0])
            print("Answer: " + item[1])

    elif answer == "no":
        print("quiting the program")
        exit()
    else:
        print("Invalid input. Please type yes or no.")


# call the main function
if __name__ == "__main__":
    main()