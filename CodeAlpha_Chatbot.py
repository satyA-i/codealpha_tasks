#chatbotd
def chatbot():
    while True:
         input1=input("Enter your query(To exit enter 'Exit'):")
         if input1 in ["hi","hello","Hello","Hi"]:
             print("Hi!")
         elif input1 in ["how are you",'How are you']:
             print("I am fine Thanks!")
         elif input1 in ["bye","BYE","Bye"]:
             print("Goodbye!")
             break
         elif input1 not in ['Exit',"exit"]:
             print("please enter correct input,Thankyou!")
         else:
             if input1 in ['Exit',"exit"]:
                 break
    print("Thank you for interacting with chatbot")
chatbot()
