Email_Box = [("subject1", "mailBody1"), ("subject2", "mailBody2"), 
             ("subject3", "mailBody3 win"), ("subject4", "mailBody4")]

Spam = []
Archive = []
Trash = []

Spam_Identifer_keywords = ["urgent money", "lottery", "free", "win"]

for list_item in Email_Box:
    for spam_words in Spam_Identifer_keywords:
      if spam_words in list_item[1]:
         Spam.append(list_item)

print(Spam)
print(Email_Box)