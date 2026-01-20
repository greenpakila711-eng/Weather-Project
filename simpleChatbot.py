# Simple Chatbot
def response(user_input):
    user_input=user_input.lower()
    if 'hellow' in user_input:
        return "Hi,Dear,how r you"
    elif 'how are' in user_input:
        return "I am gd and you?"
    elif 'name' in user_input:
        return "My name is Simple Chatbot"
    elif 'created' in user_input:
        return 'Tanim has created me'
    else:
        return "Sry i can't generate response"
    
print("Yey,,Welcome to our Chatbot")
while True:
    tanim=input("Say What u want to know= ")
    if "bye" in tanim.lower():
        break

    tanjim=response(tanim)
    print("Output=",tanjim)

    


