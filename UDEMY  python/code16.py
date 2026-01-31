# import requests
# import json
# import pprint
# import random
# import html

# score_correct=0
# score_uncorrect=0

# url="https://opentdb.com/api.php?amount=10"
# endgame=""

# while endgame!="quit":
#     r=requests.get(url)
#     if(r.status_code !=200):
#         endgame("Sorry, there was a error plz try again.")
#     else:
#         answer_number=1
#         data=json.loads(r.text)
#         question=data['results'][0]['question']
#         answers=data['results'][0]['incorrect_answers']
#         correct_answer=data['results'][0]['correct_answer']
#         answers.append(correct_answer)
#         random.shuffle(answers)
        
#         print(html.unescape(question) + "\n")
        
#         for answers in answers:
#             print(str(answer_number) + "-" + html.unescape(answers))
#             answer_number+=1
#         user_answer=input("\n type the numbers of correct answer")
#         user_answer=answers[int(user_answer)-1]
#         if user_answer==correct_answer:
#             print("\n congratulation! you got it " + html.unescape(correct_answer))
#             score_correct+=1
        
#         else:
#             print("sorry" + html.unescape(user_answer) + "is incorrect the correct on is ::" + html.unescape(correct_answer))
#             score_uncorrect+=1
        
#         print("\n###############################")
        
#         endgame=input("\n press enter to play game or type 'quit' to quit the game").lower()

# print("\n thanks for playing")
        # pprint.pprint(data)
        # input("press enter to get new question")
        
        
        
        
        
        
        
# import requests
# import json
# import random
# import html

# score_correct = 0
# score_uncorrect = 0

# url = "https://opentdb.com/api.php?amount=10"
# endgame = ""

# while endgame != "quit":
#     r = requests.get(url)
#     if r.status_code != 200:
#         print("Sorry, there was an error. Please try again.")
#         endgame = input("Press enter to retry or 'quit': ").lower()
#         continue
    
#     data = json.loads(r.text)
#     for q in data['results']:  # Process all questions
#         question = html.unescape(q['question'])
#         correct_answer = q['correct_answer']
#         answers = q['incorrect_answers'][:]
#         answers.append(correct_answer)
#         random.shuffle(answers)
        
#         print(question + "\n")
#         for i, ans in enumerate(answers, 1):
#             print(f"{i}- {html.unescape(ans)}")
        
#         try:
#             choice = int(input("\nType the number of your answer: "))
#             user_answer = answers[choice - 1]
            
#             if user_answer == correct_answer:
#                 print(f"\nCongratulations! {html.unescape(correct_answer)}")
#                 score_correct += 1
#             else:
#                 print(f"Sorry, {html.unescape(user_answer)} is incorrect. Correct: {html.unescape(correct_answer)}")
#                 score_uncorrect += 1
#         except (ValueError, IndexError):
#             print("Invalid input. Skipping this question.")
        
#         print("\n" + "="*50)
    
#     endgame = input("Press enter for new questions or 'quit': ").lower()

# print(f"\nThanks for playing! Correct: {score_correct}, Incorrect: {score_uncorrect}")
