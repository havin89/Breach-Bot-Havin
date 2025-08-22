#Breach Bot Starter Code
breachYear = 2019

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?: ")
print("Nice to meet you " + userName)

#Recounts year of breach
todaysYear = input("What year is it?: ")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since Facebook data breach!\n")

#Introduces breach
print("Would you like to learn about the Facebook data 2019 breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: In(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("In 2019, hackers exploited a vulnerability in Facebook’s contact importer tool to scrape personal data from over 530 million users, which was later leaked online.\n")
  
  elif topic.lower() == "b":
    print("Facebook patched the vulnerability, released a public statement, and advised users to tighten privacy settings and watch for scams.\n")
  
  elif topic.lower() == "c":
    break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.\n")
  
  input("Press enter to continue\n")


#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print( "What would you like to learn more about? Enter the lowercase letter of the following options: In (a) relation to the CIA Triad, (b) my reaction, (c) my advice, or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("This breach mainly impacted Confidentiality because it exposed sensitive personal data, like phone numbers and emails, to unauthorized parties. This loss of privacy increased the risk of scams, phishing, and identity theft for millions of users.\n")

  elif topic.lower() == "b":
    print("I agree with the organization’s response because Facebook quickly patched the vulnerability once it was discovered and took steps to prevent similar incidents in the future. While they could have improved user communication, addressing the root cause and updating their security systems showed they were taking the breach seriously.\n")

  elif topic.lower() == "c":
    print("My advice would be to check if their data was part of the breach using a trusted website like “Have I Been Pwned,” set unique passwords for every account, avoid clicking unknown links, and consider using a password manager to keep their accounts safer.\n")

  elif topic.lower() == "d":
    break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.\n")

  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")